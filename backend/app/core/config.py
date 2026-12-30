from functools import lru_cache
from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "ArthaOS API"
    api_prefix: str = "/api/v1"
    database_url: str = "sqlite:///./arthaos.db"
    jwt_secret: str = "change-me-in-production"
    jwt_algorithm: str = "HS256"
    access_token_minutes: int = 60 * 24
    upload_dir: Path = Path("storage/uploads")
    financial_data_key: str | None = None
    allowed_origins: list[str] = ["http://localhost:3000", "http://127.0.0.1:3000", "http://frontend:3000"]

    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8")


@lru_cache
def get_settings() -> Settings:
    settings = Settings()
    settings.upload_dir.mkdir(parents=True, exist_ok=True)
    return settings
