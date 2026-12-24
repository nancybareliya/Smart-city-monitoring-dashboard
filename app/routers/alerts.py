
from fastapi import APIRouter, HTTPException
from app.database import get_connection

router = APIRouter(prefix="/api/alerts", tags=["Smart Alerts"])


@router.get("")
def list_alerts():
    with get_connection() as conn:
        rows = conn.execute(
            "SELECT * FROM alerts ORDER BY id DESC"
        ).fetchall()

        return {
            "total": len(rows),
            "alerts": [dict(row) for row in rows]
        }


@router.get("/{alert_id}")
def get_alert(alert_id: int):
    with get_connection() as conn:
        row = conn.execute(
            "SELECT * FROM alerts WHERE id = ?",
            (alert_id,)
        ).fetchone()

        if not row:
            raise HTTPException(404, "Alert not found")

        return dict(row)


@router.patch("/{alert_id}/acknowledge")
def acknowledge_alert(alert_id: int):
    with get_connection() as conn:
        cur = conn.execute(
            """UPDATE alerts
               SET status = 'Acknowledged',
                   acknowledged_at = CURRENT_TIMESTAMP
               WHERE id = ? AND status = 'New'""",
            (alert_id,)
        )

        if cur.rowcount == 0:
            raise HTTPException(404, "New alert not found")

        return {"message": "Alert acknowledged", "alert_id": alert_id}


@router.patch("/{alert_id}/resolve")
def resolve_alert(alert_id: int):
    with get_connection() as conn:
        cur = conn.execute(
            """UPDATE alerts
               SET status = 'Resolved',
                   resolved_at = CURRENT_TIMESTAMP
               WHERE id = ? AND status != 'Resolved'""",
            (alert_id,)
        )

        if cur.rowcount == 0:
            raise HTTPException(404, "Alert not found or already resolved")

        return {"message": "Alert resolved", "alert_id": alert_id}
