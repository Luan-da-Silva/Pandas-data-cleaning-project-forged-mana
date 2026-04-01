# ADR-001: Use structlog for Structured Logging

## Status
Accepted

## Context
The source notebooks use `print()` for output. The production API requires structured, machine-parseable logging for observability. The CLAUDE.md contract specifies JSON-rendered logging with `configure_logging()` called at startup.

## Decision
Use `structlog` with JSON renderer in production mode and console renderer in debug mode. All `print()` calls are replaced with appropriate structlog calls at the correct log level.

## Consequences
- All log output is JSON in production, enabling ingestion by log aggregators
- Debug mode provides human-readable console output for local development
- `structlog` adds a production dependency but is lightweight and well-maintained
