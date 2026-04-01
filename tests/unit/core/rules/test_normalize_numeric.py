"""Tests for NormalizeNumericRule."""

import pandas as pd

from data_cleaning.core.rules.normalize_numeric import NormalizeNumericRule


class TestNormalizeNumericRule:
    """Test suite for NormalizeNumericRule."""

    def test_happy_path_converts_clean_numbers(self) -> None:
        """Verify clean numeric strings are converted to float."""
        rule = NormalizeNumericRule(column="val", target_column="val_norm")
        df = pd.DataFrame({"val": ["12.5", "15.0"]})
        result = rule.apply(df)
        assert result["val_norm"].tolist() == [12.5, 15.0]

    def test_happy_path_comma_decimal(self) -> None:
        """Verify comma decimal separators are replaced and parsed."""
        rule = NormalizeNumericRule(column="val", target_column="val_norm")
        df = pd.DataFrame({"val": ["20,3"]})
        result = rule.apply(df)
        assert result["val_norm"].iloc[0] == 20.3

    def test_negative_input_junk_becomes_nan(self) -> None:
        """Verify non-numeric strings become NaN."""
        rule = NormalizeNumericRule(column="val", target_column="val_norm")
        df = pd.DataFrame({"val": ["junk_value", ""]})
        result = rule.apply(df)
        assert result["val_norm"].isna().all()

    def test_strips_spaces_before_conversion(self) -> None:
        """Verify leading/trailing spaces are handled."""
        rule = NormalizeNumericRule(column="val", target_column="val_norm")
        df = pd.DataFrame({"val": [" 12.5 "]})
        result = rule.apply(df)
        assert result["val_norm"].iloc[0] == 12.5
