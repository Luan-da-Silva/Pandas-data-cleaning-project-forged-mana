"""Tests for NormalizeRegionCasingRule."""

import pandas as pd

from data_cleaning.core.rules.normalize_region_casing import NormalizeRegionCasingRule


class TestNormalizeRegionCasingRule:
    """Test suite for NormalizeRegionCasingRule."""

    def test_happy_path_title_cases_region(self) -> None:
        """Verify region values are converted to title case."""
        rule = NormalizeRegionCasingRule()
        df = pd.DataFrame({"Region": ["south", "EAST", "north", "West"]})
        result = rule.apply(df)
        assert result["Region"].tolist() == ["South", "East", "North", "West"]

    def test_negative_input_no_region_column(self) -> None:
        """Verify rule handles DataFrame without Region column gracefully."""
        rule = NormalizeRegionCasingRule()
        df = pd.DataFrame({"Other": ["value"]})
        result = rule.apply(df)
        assert "Other" in result.columns

    def test_special_characters_preserved(self) -> None:
        """Verify special characters like '??' are preserved after title case."""
        rule = NormalizeRegionCasingRule()
        df = pd.DataFrame({"Region": ["??"]})
        result = rule.apply(df)
        assert result["Region"].iloc[0] == "??"
