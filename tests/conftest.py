"""Global test fixtures for the data cleaning test suite."""

import pandas as pd
import pytest
from fastapi.testclient import TestClient

from data_cleaning.api.app import create_app


@pytest.fixture()
def app_client() -> TestClient:
    """Create a FastAPI TestClient for integration tests.

    Returns:
        TestClient: A test client bound to the application.
    """
    app = create_app()
    return TestClient(app)


@pytest.fixture()
def messy_dataframe() -> pd.DataFrame:
    """Create a messy DataFrame matching the source notebook's test data.

    Returns:
        pd.DataFrame: A DataFrame with intentionally messy data.
    """
    return pd.DataFrame(
        {
            "Date": [
                "2024-01-01",
                "01/02/2024",
                "2024/01/03",
                "",
                "2024-01-05",
                "junk_row",
                "2024-01-05",
            ],
            "Rainfall(mm)": [
                " 12.5 ",
                "NaN",
                "15.0",
                "",
                "20,3",
                "junk_value",
                "20,3",
            ],
            "Region": [
                "North",
                "south",
                "EAST",
                "West",
                "north",
                "??",
                "north",
            ],
            "Note": [
                "ok",
                "error",
                "ok",
                "missing",
                "ok",
                "not needed",
                "ok",
            ],
        }
    )
