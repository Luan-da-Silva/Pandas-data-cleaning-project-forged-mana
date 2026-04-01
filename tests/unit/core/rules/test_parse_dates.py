"""Tests for ParseDatesRule."""

import pandas as pd

from data_cleaning.core.rules.parse_dates import ParseDatesRule


class TestParseDatesRule:
    """Test suite for ParseDatesRule."""

    def test_happy_path_parses_iso_date(self) -> None:
        """Verify valid ISO dates are parsed correctly."""
        rule = ParseDatesRule()
        df = pd.DataFrame({"Date": ["2024-01-01", "2024-01-05"]})
        result = rule.apply(df)
        assert result["Date_parsed"].notna().all()

    def test_negative_input_invalid_date_becomes_nat(self) -> None:
        """Verify invalid date strings become NaT."""
        rule = ParseDatesRule()
        df = pd.DataFrame({"Date": ["junk_row", ""]})
        result = rule.apply(df)
        assert result["Date_parsed"].isna().all()

    def test_mixed_valid_and_invalid(self) -> None:
        """Verify mixed input produces correct NaT/datetime mix."""
        rule = ParseDatesRule()
        df = pd.DataFrame({"Date": ["2024-01-01", "junk"]})
        result = rule.apply(df)
        assert result["Date_parsed"].notna().iloc[0]
        assert result["Date_parsed"].isna().iloc[1]
