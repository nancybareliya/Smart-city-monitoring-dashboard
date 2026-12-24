from fastapi import APIRouter, HTTPException, Query
from app.database import get_connection
from app.schemas import ReportCreate, ReportUpdate

router = APIRouter(prefix="/api/reports", tags=["Reports"])

def get_alert_priority(category, description):
    text = description.lower()

    high_keywords = [
        "leakage", "burst", "flood", "accident",
        "dangerous", "collapse", "fire", "emergency"
    ]

    if any(word in text for word in high_keywords):
        return "High"

    if category in ["Roads", "Water", "Traffic", "Sanitation"]:
        return "Medium"

    return "Low"




@router.post("", status_code=201)
def create_report(data: ReportCreate):
    with get_connection() as conn:
        cur = conn.execute(
            """INSERT INTO reports
            (title, description, category, location, city)
            VALUES (?, ?, ?, ?, ?)""",
            (
                data.title,
                data.description,
                data.category,
                data.location,
                data.city
            )
        )

        report_id = cur.lastrowid

        priority = get_alert_priority(
            data.category,
            data.description
        )

        conn.execute(
            """INSERT INTO alerts
            (report_id, title, message, priority)
            VALUES (?, ?, ?, ?)""",
            (
                report_id,
                f"{priority} Priority: {data.category}",
                f"{data.title} - {data.location}",
                priority
            )
        )

        row = conn.execute(
            "SELECT * FROM reports WHERE id = ?",
            (report_id,)
        ).fetchone()

        return dict(row)

@router.get("")
def list_reports(
    status: str | None = Query(default=None),
    category: str | None = Query(default=None),
    city: str | None = Query(default=None)
):
    sql = "SELECT * FROM reports WHERE 1=1"
    params = []

    if city:
        sql += " AND LOWER(city) = LOWER(?)"
        params.append(city.strip())

    if status:
        sql += " AND status = ?"
        params.append(status)

    if category:
        sql += " AND category = ?"
        params.append(category)

    sql += " ORDER BY id DESC"

    with get_connection() as conn:
        rows = conn.execute(sql, params).fetchall()

        return {
            "total": len(rows),
            "reports": [dict(r) for r in rows]
        }

@router.get("/{report_id}")
def get_report(report_id: int):
    with get_connection() as conn:
        row = conn.execute("SELECT * FROM reports WHERE id = ?", (report_id,)).fetchone()
        if not row:
            raise HTTPException(404, "Report not found")
        return dict(row)

@router.put("/{report_id}")
def replace_report(report_id: int, data: ReportCreate):
    with get_connection() as conn:
        cur = conn.execute(
            """
            UPDATE reports
            SET title=?, description=?, category=?, location=?, city=?
            WHERE id=?
            """,
            (
                data.title,
                data.description,
                data.category,
                data.location,
                data.city,
                report_id
            )
        )

        if cur.rowcount == 0:
            raise HTTPException(404, "Report not found")

        return dict(
            conn.execute(
                "SELECT * FROM reports WHERE id=?",
                (report_id,)
            ).fetchone()
        )

@router.patch("/{report_id}")
def update_report(report_id: int, data: ReportUpdate):
    changes = data.model_dump(exclude_unset=True, exclude_none=True)
    if not changes: raise HTTPException(400, "Provide at least one field to update")
    with get_connection() as conn:
        if not conn.execute("SELECT id FROM reports WHERE id=?", (report_id,)).fetchone():
            raise HTTPException(404, "Report not found")
        assignments = ", ".join(f"{key}=?" for key in changes)
        conn.execute(f"UPDATE reports SET {assignments} WHERE id=?", (*changes.values(), report_id))
        return dict(conn.execute("SELECT * FROM reports WHERE id=?", (report_id,)).fetchone())

@router.delete("/{report_id}")
def delete_report(report_id: int):
    with get_connection() as conn:
        cur = conn.execute("DELETE FROM reports WHERE id=?", (report_id,))
        if cur.rowcount == 0: raise HTTPException(404, "Report not found")
        return {"message": "Report deleted", "report_id": report_id}
