from fastapi import APIRouter, HTTPException
from app.database import get_connection
from app.schemas import CityCreate

router = APIRouter(prefix="/api/cities", tags=["Cities"])

@router.get("")
def list_cities():
    with get_connection() as conn:
        rows = conn.execute("SELECT * FROM cities ORDER BY name").fetchall()
        return {"total": len(rows), "cities": [dict(r) for r in rows]}

@router.post("", status_code=201)
def add_city(city: CityCreate):
    try:
        with get_connection() as conn:
            cur = conn.execute(
                "INSERT INTO cities (name, latitude, longitude) VALUES (?, ?, ?)",
                (city.name.strip(), city.latitude, city.longitude)
            )
            return dict(conn.execute("SELECT * FROM cities WHERE id=?", (cur.lastrowid,)).fetchone())
    except Exception as exc:
        if "UNIQUE constraint failed" in str(exc):
            raise HTTPException(409, "City already exists")
        raise
