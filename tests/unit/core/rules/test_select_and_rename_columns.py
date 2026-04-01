"""Tests for SelectAndRenameColumnsRule."""

import pandas as pd

from data_cleaning.core.rules.select_and_rename_columns import (
    SelectAndRenameColumnsRule,
)


class TestSelectAndRenameColumnsRule:
    """Test suite for SelectAndRenameColumnsRule."""

    def test_happy_path_selects_and_renames(self) -> None:
        """Verify columns are selected and renamed correctly."""
        rule = SelectAndRenameColumnsRule(
            columns=["a", "b"], rename_map={"a": "alpha", "b": "beta"}
        )
        df = pd.DataFrame({"a": [1], "b": [2], "c": [3]})
        result = rule.apply(df)
        assert list(result.columns) == ["alpha", "beta"]
        assert result["alpha"].iloc[0] == 1

    def test_negative_input_missing_column_raises(self) -> None:
        """Verify missing column raises KeyError."""
        rule = SelectAndRenameColumnsRule(columns=["missing"], rename_map={})
        df = pd.DataFrame({"a": [1]})
        try:
            rule.apply(df)
            assert False, "Expected KeyError"  # noqa: B011
        except KeyError:
            pass
