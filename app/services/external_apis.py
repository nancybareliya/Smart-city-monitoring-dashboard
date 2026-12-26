import os
import httpx
from fastapi import HTTPException


async def get_weather(latitude: float, longitude: float):
    async with httpx.AsyncClient(timeout=15) as client:

        # Try Open-Meteo first
        try:
            response = await client.get(
                "https://api.open-meteo.com/v1/forecast",
                params={
                    "latitude": latitude,
                    "longitude": longitude,
                    "current": "temperature_2m,relative_humidity_2m,apparent_temperature,precipitation,weather_code,wind_speed_10m",
                    "timezone": "auto"
                }
            )
            response.raise_for_status()
            return response.json()

        except httpx.HTTPError:
            pass

        # Use WeatherAPI as backup
        key = os.getenv("WEATHERAPI_KEY")

        if not key:
            raise HTTPException(
                status_code=503,
                detail="WEATHERAPI_KEY is missing."
            )

        try:
            response = await client.get(
                "https://api.weatherapi.com/v1/current.json",
                params={
                    "key": key,
                    "q": f"{latitude},{longitude}",
                    "aqi": "no"
                }
            )
            response.raise_for_status()
            data = response.json()
            current = data["current"]

            return {
                "latitude": latitude,
                "longitude": longitude,
                "current": {
                    "time": current["last_updated"],
                    "temperature_2m": current["temp_c"],
                    "relative_humidity_2m": current["humidity"],
                    "apparent_temperature": current["feelslike_c"],
                    "precipitation": current["precip_mm"],
                    "weather_code": current["condition"]["code"],
                    "wind_speed_10m": current["wind_kph"]
                },
                "source": "WeatherAPI"
            }

        except httpx.HTTPError:
            raise HTTPException(
                status_code=502,
                detail="Open-Meteo and WeatherAPI are both unavailable."
            )


async def get_air_quality(latitude: float, longitude: float):
    url = "https://air-quality-api.open-meteo.com/v1/air-quality"
    params = {
        "latitude": latitude, "longitude": longitude,
        "current": "pm10,pm2_5,carbon_monoxide,nitrogen_dioxide,ozone,us_aqi",
        "timezone": "auto"
    }
    async with httpx.AsyncClient(timeout=15) as client:
        response = await client.get(url, params=params)
        response.raise_for_status()
        return response.json()

async def get_traffic(latitude: float, longitude: float):
    key = os.getenv("TOMTOM_API_KEY")
    if not key:
        raise HTTPException(503, "Traffic service needs a TomTom API key. Add TOMTOM_API_KEY to your .env file.")
    url = f"https://api.tomtom.com/traffic/services/4/flowSegmentData/absolute/10/json"
    params = {"point": f"{latitude},{longitude}", "key": key}
    async with httpx.AsyncClient(timeout=15) as client:
        response = await client.get(url, params=params)
        if response.status_code == 401:
            raise HTTPException(502, "TomTom rejected the API key. Check TOMTOM_API_KEY.")
        response.raise_for_status()
        return response.json()
