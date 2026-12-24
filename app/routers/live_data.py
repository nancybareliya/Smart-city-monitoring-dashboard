
from fastapi import APIRouter, Query, HTTPException
from app.database import get_connection
from app.services.external_apis import get_weather, get_air_quality, get_traffic

router = APIRouter(prefix="/api/live", tags=["Live City Data"])


def get_city_coordinates(city, latitude, longitude):
    if city:
        with get_connection() as conn:
            row = conn.execute(
                "SELECT latitude, longitude FROM cities WHERE LOWER(name) = LOWER(?)",
                (city.strip(),)
            ).fetchone()

        if not row:
            raise HTTPException(404, "City not found")

        return row["latitude"], row["longitude"]

    if latitude is None and longitude is None:
        return 26.2183, 78.1828

    if latitude is None or longitude is None:
        raise HTTPException(400, "Provide both latitude and longitude")

    return latitude, longitude


@router.get("/weather")
async def weather(
    city: str | None = Query(default=None),
    latitude: float | None = Query(default=None, ge=-90, le=90),
    longitude: float | None = Query(default=None, ge=-180, le=180)
):
    try:
        lat, lon = get_city_coordinates(city, latitude, longitude)
        return await get_weather(lat, lon)
    except HTTPException:
        raise
    except Exception as exc:
        raise HTTPException(502, f"Weather service unavailable: {exc}")


@router.get("/air-quality")
async def air_quality(
    city: str | None = Query(default=None),
    latitude: float | None = Query(default=None, ge=-90, le=90),
    longitude: float | None = Query(default=None, ge=-180, le=180)
):
    try:
        lat, lon = get_city_coordinates(city, latitude, longitude)
        return await get_air_quality(lat, lon)
    except HTTPException:
        raise
    except Exception as exc:
        raise HTTPException(502, f"Air quality service unavailable: {exc}")


@router.get("/traffic")
async def traffic(
    city: str | None = Query(default=None),
    latitude: float | None = Query(default=None, ge=-90, le=90),
    longitude: float | None = Query(default=None, ge=-180, le=180)
):
    try:
        lat, lon = get_city_coordinates(city, latitude, longitude)
        return await get_traffic(lat, lon)
    except HTTPException:
        raise
    except Exception as exc:
        raise HTTPException(502, f"Traffic service unavailable: {exc}")
