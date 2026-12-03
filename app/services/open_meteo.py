import httpx
from configs import config
from fastapi import HTTPException


async def request_data(latitude: float, longitude: float, daily: str = "", hourly="") -> dict:
    api_url = config.meteo_api.url

    daily = "&daily=" + daily if daily else ""
    hourly = "&hourly=" + hourly if hourly else ""
    url = f"{api_url}?latitude={latitude}&longitude={longitude}{daily}{hourly}"

    try:
        async with httpx.AsyncClient(timeout=120) as client:
            response = await client.get(url)
            response.raise_for_status()
            return response.json()
    except Exception as e:
        raise HTTPException(status_code=502, detail=f"Error fetching data from external service. {e}")
