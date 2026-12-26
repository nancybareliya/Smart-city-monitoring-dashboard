import time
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
    try:
        lat, lon = get_city_coordinates(city, latitude, longitude)

        cache_key = (lat, lon)
        current_time = time.time()

        # Check whether cached weather data is still valid
        cached = weather_cache.get(cache_key)

        if cached:
            saved_time, saved_data = cached

            if current_time - saved_time < WEATHER_CACHE_DURATION:
                return saved_data

        # Fetch fresh weather data
        weather_data = await get_weather(lat, lon)

        # Save fresh data in cache
        weather_cache[cache_key] = (current_time, weather_data)

        return weather_data

    except HTTPException:
        raise
    except Exception as exc:
        # If the weather provider fails, use previously cached data if available
        cached = weather_cache.get(cache_key) if "cache_key" in locals() else None

        if cached:
            return cached[1]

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

