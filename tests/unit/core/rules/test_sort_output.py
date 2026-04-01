"""Tests for SortOutputRule."""

import pandas as pd

from data_cleaning.core.rules.sort_output import SortOutputRule


class TestSortOutputRule:
    """Test suite for SortOutputRule."""

    def test_happy_path_sorts_ascending(self) -> None:
        """Verify rows are sorted by specified columns."""
        rule = SortOutputRule(by=["val"])
        df = pd.DataFrame({"val": [3, 1, 2]})
        result = rule.apply(df)
        assert result["val"].tolist() == [1, 2, 3]

    def test_negative_input_empty_dataframe(self) -> None:
        """Verify empty DataFrame passes through gracefully."""
        rule = SortOutputRule(by=["val"])
        df = pd.DataFrame({"val": pd.Series([], dtype="int64")})
        result = rule.apply(df)
        assert len(result) == 0

    def test_resets_index(self) -> None:
        """Verify index is reset after sorting."""
        rule = SortOutputRule(by=["val"])
        df = pd.DataFrame({"val": [3, 1, 2]})
        result = rule.apply(df)
        assert list(result.index) == [0, 1, 2]
