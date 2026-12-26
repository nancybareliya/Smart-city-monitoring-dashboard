import time
import json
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

# Weather cache: stores data for 10 minutes
weather_cache = {}
WEATHER_CACHE_DURATION = 600



@router.get("/weather")
async def weather(
    city: str | None = Query(default=None),
    latitude: float | None = Query(default=None, ge=-90, le=90),
    longitude: float | None = Query(default=None, ge=-180, le=180)
):
    # Get city coordinates
    lat, lon = get_city_coordinates(city, latitude, longitude)

    cache_key = (lat, lon)
    current_time = time.time()

    # Check cache
    cached = weather_cache.get(cache_key)

    if cached:
        saved_time, saved_data = cached

        # Return fresh cached data
        if current_time - saved_time < WEATHER_CACHE_DURATION:
            return saved_data

    try:
        # Fetch fresh weather
        weather_data = await get_weather(lat, lon)

        # Save successful response
        weather_cache[cache_key] = (time.time(), weather_data)

        return weather_data

    except HTTPException:
        # Return older cached data if available
        if cached:
            return cached[1]
        raise

    except Exception as exc:
        # Return older cached data if available
        if cached:
            return cached[1]

        raise HTTPException(
            status_code=502,
            detail=f"Weather service unavailable: {exc}"
        )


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

