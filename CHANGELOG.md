# Changelog

## [Unreleased]

### Summary
Complete transformation from Jupyter notebook to production-ready FastAPI application.

### Added
- FastAPI application with `create_app()` factory pattern
- Cleaning pipeline with 9 concrete rules implementing `CleaningRule` ABC
- Pydantic request/response models with input validation
- Structured logging via structlog with JSON renderer
- Configuration via pydantic-settings (environment variables)
- CORS middleware and global error handlers
- Comprehensive test suite (unit, integration, golden dataset, PII)
- Golden dataset for behavioral non-regression
- Architecture Decision Records (ADRs)
- CI/CD workflow (GitHub Actions)
- Business rules catalog extracted from notebook
- Impact map with endpoints, contracts, and risk assessment

### Changed
- Migrated all notebook logic to modular, testable Python modules
- Replaced `print()` calls with structured logging

### Removed
- Direct filesystem I/O from business logic
- matplotlib dependency (visualization not in API scope)
