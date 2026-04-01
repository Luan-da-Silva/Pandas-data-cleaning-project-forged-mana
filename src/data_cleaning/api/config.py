"""Application configuration via pydantic-settings BaseSettings."""

__all__ = ["Settings", "get_settings"]

import functools

from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """Application settings loaded from environment variables.

    Attributes:
        app_name: Display name of the application.
        app_version: Semantic version string.
        debug: Enable debug mode with verbose logging.
        log_level: Logging level (DEBUG, INFO, WARNING, ERROR, CRITICAL).
        allowed_origins: Comma-separated list of CORS allowed origins.
    """

    app_name: str = "Data Cleaning API"
    app_version: str = "1.0.0"
    debug: bool = False
    log_level: str = "INFO"
    allowed_origins: str = "*"

    model_config = {"env_prefix": "DC_", "env_file": ".env"}


@functools.lru_cache(maxsize=1)
def get_settings() -> Settings:
    """Return cached application settings singleton.

    Returns:
        Settings: The application settings instance.
    """
    return Settings()
