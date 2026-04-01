"""Tests for DropInvalidDatesRule."""

import pandas as pd

from data_cleaning.core.rules.drop_invalid_dates import DropInvalidDatesRule


class TestDropInvalidDatesRule:
    """Test suite for DropInvalidDatesRule."""

    def test_happy_path_keeps_valid_dates(self) -> None:
        """Verify rows with valid dates are kept."""
        rule = DropInvalidDatesRule()
        df = pd.DataFrame({"Date_parsed": pd.to_datetime(["2024-01-01", "2024-01-05"])})
        result = rule.apply(df)
        assert len(result) == 2

    def test_negative_input_drops_nat_rows(self) -> None:
        """Verify rows with NaT dates are dropped."""
        rule = DropInvalidDatesRule()
        df = pd.DataFrame(
            {"Date_parsed": pd.to_datetime(["2024-01-01", "invalid"], errors="coerce")}
        )
        result = rule.apply(df)
        assert len(result) == 1

    def test_all_invalid_returns_empty(self) -> None:
        """Verify all-invalid input returns empty DataFrame."""
        rule = DropInvalidDatesRule()
        df = pd.DataFrame({"Date_parsed": pd.to_datetime(["bad", "worse"], errors="coerce")})
        result = rule.apply(df)
        assert len(result) == 0
