from functools import lru_cache
from typing import Literal

from pydantic import PostgresDsn
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Application settings, read from environment variables and the .env file."""

    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    app_name: str = "AI Shopping Assistant"
    environment: Literal["local", "test", "production"] = "local"
    database_url: PostgresDsn


@lru_cache
def get_settings() -> Settings:
    return Settings()
