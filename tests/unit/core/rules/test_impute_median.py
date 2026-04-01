"""Tests for ImputeMedianRule."""

import numpy as np
import pandas as pd

from data_cleaning.core.rules.impute_median import ImputeMedianRule


class TestImputeMedianRule:
    """Test suite for ImputeMedianRule."""

    def test_happy_path_fills_nan_with_median(self) -> None:
        """Verify NaN values are replaced with column median."""
        rule = ImputeMedianRule(column="val")
        df = pd.DataFrame({"val": [10.0, np.nan, 20.0]})
        result = rule.apply(df)
        assert result["val"].tolist() == [10.0, 15.0, 20.0]

    def test_negative_input_no_nans(self) -> None:
        """Verify complete data passes through unchanged."""
        rule = ImputeMedianRule(column="val")
        df = pd.DataFrame({"val": [10.0, 20.0, 30.0]})
        result = rule.apply(df)
        assert result["val"].tolist() == [10.0, 20.0, 30.0]

    def test_all_nan_produces_nan(self) -> None:
        """Verify all-NaN column stays NaN (median of empty is NaN)."""
        rule = ImputeMedianRule(column="val")
        df = pd.DataFrame({"val": [np.nan, np.nan]})
        result = rule.apply(df)
        assert result["val"].isna().all()
