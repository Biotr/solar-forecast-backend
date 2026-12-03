import os


class MeteoApiConfigs:
    url: str = os.getenv("METEO_API_URL", "http://api.open-meteo.com/v1/forecast")


class CORSMiddlewareConfigs:
    origins: list[str] = os.getenv("ALLOWED_ORIGINS", "*").strip().split(",")
    credentials: bool = os.getenv("ALLOW_CREDENTIALS", "true").lower() in ("true", "1")
    methods: list[str] = os.getenv("ALLOWED_METHODS", "*").strip().split(",")
    headers: list[str] = os.getenv("ALLOWED_HEADERS", "*").strip().split(",")


class AppConfigs:
    cors: CORSMiddlewareConfigs = CORSMiddlewareConfigs()
    meteo_api: MeteoApiConfigs = MeteoApiConfigs()


config = AppConfigs()
