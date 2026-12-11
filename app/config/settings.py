"""Settings for the app, read from environment variables."""
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """If a variable isn't set, the default value below is used."""

    model_config = SettingsConfigDict(env_file=".env")

    app_name: str = "patient-monitoring-assistant"
    app_version: str = "0.1.0"
    environment: str = "local"
    log_level: str = "INFO"


def get_settings() -> Settings:
    """Return the current settings."""
    return Settings()
