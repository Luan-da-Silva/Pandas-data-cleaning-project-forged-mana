"""Golden dataset tests — behavioral non-regression from notebook output."""

import json
from pathlib import Path

import pandas as pd

from data_cleaning.api.dependencies import get_cleaning_pipeline

GOLDEN_DIR = Path(__file__).parent.parent / "docs" / "golden-dataset"


def _load_golden(name: str) -> dict:
    """Load a golden dataset scenario file."""
    path = GOLDEN_DIR / name
    with open(path) as f:
        return json.load(f)


class TestGoldenDatasetHappyPath:
    """Non-regression tests based on golden dataset from notebook."""

    def test_golden_happy_path_clean_valid_records(self) -> None:
        """Verify valid records produce expected cleaned output."""
        scenario = _load_golden("happy_path_valid_records.json")
        pipeline = get_cleaning_pipeline()
        df = pd.DataFrame(scenario["input"])
        result = pipeline.run(df)
        expected = scenario["expected_output"]
        assert len(result) == len(expected)
        for i, row in enumerate(expected):
            assert str(result.iloc[i]["Date"]).startswith(row["Date"][:10])
            assert result.iloc[i]["Region"] == row["Region"]
            assert abs(result.iloc[i]["Rainfall(mm)"] - row["Rainfall(mm)"]) < 0.01

    def test_golden_negative_input_all_invalid(self) -> None:
        """Verify all-invalid records produce empty output."""
        scenario = _load_golden("negative_input_all_invalid.json")
        pipeline = get_cleaning_pipeline()
        df = pd.DataFrame(scenario["input"])
        result = pipeline.run(df)
        assert len(result) == 0


class TestGoldenDatasetMedianImputation:
    """Tests for median imputation behavior from notebook."""

    def test_golden_median_imputation(self) -> None:
        """Verify median imputation matches notebook behavior."""
        scenario = _load_golden("happy_path_median_imputation.json")
        pipeline = get_cleaning_pipeline()
        df = pd.DataFrame(scenario["input"])
        result = pipeline.run(df)
        expected = scenario["expected_output"]
        assert len(result) == len(expected)
        for i, row in enumerate(expected):
            assert abs(result.iloc[i]["Rainfall(mm)"] - row["Rainfall(mm)"]) < 0.01
