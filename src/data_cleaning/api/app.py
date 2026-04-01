"""FastAPI application factory — single entry point."""

__all__ = ["create_app"]

from fastapi import FastAPI

from data_cleaning.api.config import get_settings
from data_cleaning.api.middleware import add_middleware
from data_cleaning.api.routers import cleaning_router
from data_cleaning.logging_config import configure_logging


def create_app() -> FastAPI:
    """Create and configure the FastAPI application.

    Returns:
        FastAPI: The fully configured application instance.
    """
    settings = get_settings()
    configure_logging(log_level=settings.log_level, debug=settings.debug)

    app = FastAPI(
        title=settings.app_name,
        version=settings.app_version,
        debug=settings.debug,
    )

    add_middleware(app)
    app.include_router(cleaning_router, prefix="/api/v1")

    return app
