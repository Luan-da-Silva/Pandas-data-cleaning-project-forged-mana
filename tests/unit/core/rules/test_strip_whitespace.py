"""Tests for StripWhitespaceRule."""

import pandas as pd

from data_cleaning.core.rules.strip_whitespace import StripWhitespaceRule


class TestStripWhitespaceRule:
    """Test suite for StripWhitespaceRule."""

    def test_happy_path_strips_leading_trailing_spaces(self) -> None:
        """Verify whitespace is stripped from all string columns."""
        rule = StripWhitespaceRule()
        df = pd.DataFrame({"col1": [" hello ", "  world"], "col2": [" a ", "b  "]})
        result = rule.apply(df)
        assert result["col1"].tolist() == ["hello", "world"]
        assert result["col2"].tolist() == ["a", "b"]

    def test_negative_input_empty_dataframe(self) -> None:
        """Verify rule handles empty DataFrame gracefully."""
        rule = StripWhitespaceRule()
        df = pd.DataFrame({"col1": pd.Series([], dtype="object")})
        result = rule.apply(df)
        assert len(result) == 0

    def test_does_not_modify_original(self) -> None:
        """Verify rule does not mutate the input DataFrame."""
        rule = StripWhitespaceRule()
        df = pd.DataFrame({"col1": [" hello "]})
        rule.apply(df)
        assert df["col1"].iloc[0] == " hello "
