# Data Cleaning API

Production-ready FastAPI data cleaning pipeline, transformed from a Jupyter notebook into a structured, testable, and deployable API.

## Purpose

This API accepts messy rainfall measurement data and applies a configurable pipeline of cleaning rules to produce standardized, validated output. The pipeline reproduces the exact behavior of the original notebook (`notebooks/pandas_data_cleaning_exercise.ipynb`).

## Pre-requisites

- Python 3.9
- pip

## Setup

```bash
# Create and activate virtual environment
python3.9 -m venv .venv
source .venv/bin/activate

# Install production dependencies
pip install -e .

# Install development dependencies
pip install -e ".[dev]"
```

## Running the API

```bash
# Copy environment file and customize
cp .env.example .env

# Start the server
uvicorn data_cleaning.api.app:create_app --factory --host 0.0.0.0 --port 8000
```

## Usage

```bash
curl -X POST http://localhost:8000/api/v1/clean \
  -H "Content-Type: application/json" \
  -d '{
    "records": [
      {"Date": "2024-01-01", "Rainfall(mm)": " 12.5 ", "Region": "North", "Note": "ok"},
      {"Date": "2024-01-05", "Rainfall(mm)": "20,3", "Region": "north", "Note": "ok"}
    ]
  }'
```

## Environment Variables

| Variable | Description | Default |
|---|---|---|
| `DC_APP_NAME` | Application display name | `Data Cleaning API` |
| `DC_APP_VERSION` | Semantic version | `1.0.0` |
| `DC_DEBUG` | Enable debug mode | `false` |
| `DC_LOG_LEVEL` | Log level (DEBUG/INFO/WARNING/ERROR/CRITICAL) | `INFO` |
| `DC_ALLOWED_ORIGINS` | CORS allowed origins (comma-separated) | `*` |

## Running Tests

```bash
pytest tests/ -v --cov=src/data_cleaning --cov-report=term-missing
```

## Quality Checks

```bash
ruff check .
ruff format --check .
mypy --strict src/
pydocstyle --convention=google src/
radon cc -n C src/
```
