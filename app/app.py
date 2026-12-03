from fastapi import Depends, FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from models.request import EnergyRequest, PositionRequest
from models.response import ForecastSummary, DailyForecast
from services.forecast import SummaryForecastAnalyzer, DailyForecastAnalyzer, PVSystem
from services.open_meteo import request_data
from configs import config

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=config.cors.origins,
    allow_credentials=config.cors.credentials,
    allow_methods=config.cors.methods,
    allow_headers=config.cors.headers,
)


@app.get("/summary")
async def summary(position: PositionRequest = Depends()) -> ForecastSummary:
    latitude, longitude = position.latitude, position.longitude

    data = await request_data(
        latitude,
        longitude,
        daily="sunshine_duration,showers_sum",
        hourly="pressure_msl,temperature_2m"
    )

    try:
        forecast_analyzer = SummaryForecastAnalyzer(data["hourly"], data["daily"])
        summary_data = forecast_analyzer.get_forecast_summary()
    except KeyError as e:
        raise HTTPException(
            status_code=502, detail=f"Missing key in API data:{e}")

    return ForecastSummary(**summary_data)


@app.get("/dailyforecast")
async def daily_forecast(position: PositionRequest = Depends(), energy: EnergyRequest = Depends()) -> DailyForecast:
    latitude, longitude = position.latitude, position.longitude

    data = await request_data(
        latitude,
        longitude,
        daily="weather_code,sunshine_duration,temperature_2m_min,temperature_2m_max"
    )

    try:
        pv_system = PVSystem(energy.power, energy.efficiency)
    except ValueError as e:
        raise HTTPException(status_code=502, detail="Infalid value: {e}")

    try:
        daily_analyzer = DailyForecastAnalyzer(data["daily"])
        daily_forecast_data = daily_analyzer.get_daily_forecast(pv_system)
    except KeyError as e:
        raise HTTPException(
            status_code=502, detail=f"Missing key in API data:{e}")

    return DailyForecast(**daily_forecast_data)
