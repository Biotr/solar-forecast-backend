from math import floor
from statistics import mean


class SummaryForecastAnalyzer:
    TEMP_SCOPE = (
        (5.0, "Cold"),
        (10.0, "Cool"),
        (17.0, "Mild"),
        (25.0, "Warm")
    )

    SHOWER_SCOPE = (
        (11.0, "light rainfall"),
        (31.0, "moderate rainfall")
    )

    def __init__(self, data_hourly: dict, data_daily: dict) -> None:
        self.data_hourly = data_hourly
        self.data_daily = data_daily

    def get_forecast_summary(self) -> dict:
        average_pressure = int(round(mean(self.data_hourly["pressure_msl"]), 0))

        hourly_temperature = self.data_hourly["temperature_2m"]
        max_temperature = max(hourly_temperature)
        min_temperature = min(hourly_temperature)

        average_sunshine = floor(mean(self.data_daily["sunshine_duration"]))

        temperature_status = self._classify_temperature(mean(hourly_temperature))
        rainfall_status = self._classify_rainfall(sum(self.data_daily["showers_sum"]))

        return {
            "average_pressure": average_pressure,
            "max_temperature": max_temperature,
            "min_temperature": min_temperature,
            "average_sunshine_duration": average_sunshine,
            "weather_status": f"{temperature_status}, {rainfall_status}",
        }

    def _classify_temperature(self, avg_temp: float) -> str:
        for temperature, status in self.TEMP_SCOPE:
            if avg_temp < temperature:
                return status
        return "Hot"

    def _classify_rainfall(self, rainfall_total: float) -> str:
        if rainfall_total == 0.0:
            return "no rainfall"
        for shower_amount, status in self.SHOWER_SCOPE:
            if rainfall_total < shower_amount:
                return status
        return "heavy rainfall"


class DailyForecastAnalyzer:
    def __init__(self, daily_data: dict) -> None:
        self.daily_data = daily_data

    def get_daily_forecast(self, pv_system: PVSystem) -> dict:
        daily_energy = [
            pv_system.estimate_energy(sunshine_duration) for sunshine_duration in self.daily_data["sunshine_duration"]
        ]

        return {
            "time": self.daily_data["time"],
            "weather_code": self.daily_data["weather_code"],
            "min_temperature": self.daily_data["temperature_2m_min"],
            "max_temperature": self.daily_data["temperature_2m_max"],
            "energy": daily_energy
        }


class PVSystem:
    def __init__(self, power: float, efficiency: float) -> None:
        if power < 0:
            raise ValueError("Power cannot be lower than 0.")
        if not 0 < efficiency <= 1:
            raise ValueError("Efficiency must be in the range (0, 1]")

        self.power = power
        self.efficiency = efficiency

    def estimate_energy(self, sunshine_duration: float) -> float:
        energy = self.power * (sunshine_duration / 3600) * self.efficiency
        return round(energy, 1)
