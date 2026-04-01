"""Middleware for request logging, CORS, and global error handling."""

__all__ = ["add_middleware"]

import time
from collections.abc import Awaitable, Callable
from typing import Any

import structlog
from fastapi import FastAPI, Request, Response
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

from data_cleaning.api.config import get_settings
from data_cleaning.core.exceptions import CleaningError, ValidationError

logger: structlog.stdlib.BoundLogger = structlog.get_logger(__name__)


async def _request_logging_middleware(
    request: Request,
    call_next: Callable[[Request], Awaitable[Response]],
) -> Response:
    """Log incoming requests and outgoing responses with timing.

    Args:
        request: The incoming HTTP request.
        call_next: The next middleware or route handler.

    Returns:
        Response: The HTTP response.
    """
    start = time.monotonic()
    logger.debug(
        "request_started",
        method=request.method,
        path=str(request.url.path),
    )
    response: Response = await call_next(request)
    elapsed_ms = round((time.monotonic() - start) * 1000, 2)
    logger.info(
        "request_completed",
        method=request.method,
        path=str(request.url.path),
        status_code=response.status_code,
        elapsed_ms=elapsed_ms,
    )
    return response


async def _cleaning_error_handler(
    request: Request,
    exc: CleaningError,
) -> JSONResponse:
    """Handle domain CleaningError exceptions.

    Args:
        request: The incoming HTTP request.
        exc: The CleaningError that was raised.

    Returns:
        JSONResponse: A structured error response with HTTP 422.
    """
    logger.error(
        "cleaning_error",
        detail=str(exc),
        path=str(request.url.path),
    )
    return JSONResponse(
        status_code=422,
        content={"detail": str(exc), "error_type": "CleaningError"},
    )


async def _validation_error_handler(
    request: Request,
    exc: ValidationError,
) -> JSONResponse:
    """Handle domain ValidationError exceptions.

    Args:
        request: The incoming HTTP request.
        exc: The ValidationError that was raised.

    Returns:
        JSONResponse: A structured error response with HTTP 400.
    """
    logger.error(
        "validation_error",
        detail=str(exc),
        path=str(request.url.path),
    )
    return JSONResponse(
        status_code=400,
        content={"detail": str(exc), "error_type": "ValidationError"},
    )


async def _generic_error_handler(
    request: Request,
    exc: Exception,
) -> JSONResponse:
    """Handle unexpected exceptions with logging.

    Args:
        request: The incoming HTTP request.
        exc: The unhandled exception.

    Returns:
        JSONResponse: A structured error response with HTTP 500.
    """
    logger.error(
        "unhandled_exception",
        detail=str(exc),
        exc_type=type(exc).__name__,
        path=str(request.url.path),
    )
    return JSONResponse(
        status_code=500,
        content={"detail": "Internal server error", "error_type": "InternalError"},
    )


def add_middleware(app: FastAPI) -> None:
    """Register all middleware and exception handlers on the app.

    Args:
        app: The FastAPI application instance.
    """
    settings = get_settings()
    origins = [o.strip() for o in settings.allowed_origins.split(",")]

    app.add_middleware(
        CORSMiddleware,
        allow_origins=origins,
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    app.middleware("http")(_request_logging_middleware)

    _exc_handler: Any
    _exc_handler = _cleaning_error_handler
    app.add_exception_handler(CleaningError, _exc_handler)
    _exc_handler = _validation_error_handler
    app.add_exception_handler(ValidationError, _exc_handler)
    _exc_handler = _generic_error_handler
    app.add_exception_handler(Exception, _exc_handler)
