
from fastapi import APIRouter
from app.database import get_connection

router = APIRouter(prefix="/api/analytics", tags=["Analytics"])


@router.get("/summary")
def summary(city: str | None = None):
    with get_connection() as conn:

        where = ""
        params = []

        if city:
            where = "WHERE LOWER(city) = LOWER(?)"
            params.append(city.strip())

        total = conn.execute(
            f"SELECT COUNT(*) FROM reports {where}",
            params
        ).fetchone()[0]

        statuses = conn.execute(
            f"""
            SELECT status, COUNT(*) count
            FROM reports
            {where}
            GROUP BY status
            """,
            params
        ).fetchall()

        categories = conn.execute(
            f"""
            SELECT category, COUNT(*) count
            FROM reports
            {where}
            GROUP BY category
            """,
            params
        ).fetchall()

        recent = conn.execute(
            f"""
            SELECT * FROM reports
            {where}
            ORDER BY id DESC
            LIMIT 5
            """,
            params
        ).fetchall()

        return {
            "city": city or "All Cities",
            "total_reports": total,
            "status_breakdown": {
                r["status"]: r["count"] for r in statuses
            },
            "category_breakdown": {
                r["category"]: r["count"] for r in categories
            },
            "recent_reports": [dict(r) for r in recent]
        }
