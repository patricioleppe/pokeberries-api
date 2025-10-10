from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    POKEAPI_BASE_URL: str = "https://pokeapi.co/api/v2"
    BERRY_LIMIT: int = 64
    CACHE_TTL_SECONDS: int = 600
    APP_PORT: int = 8000

    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

settings = Settings()
