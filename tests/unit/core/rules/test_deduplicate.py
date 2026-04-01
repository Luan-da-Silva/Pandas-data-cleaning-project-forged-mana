"""Tests for DeduplicateRule."""

import pandas as pd

from data_cleaning.core.rules.deduplicate import DeduplicateRule


class TestDeduplicateRule:
    """Test suite for DeduplicateRule."""

    def test_happy_path_removes_duplicates(self) -> None:
        """Verify duplicate rows are removed (first wins)."""
        rule = DeduplicateRule(subset=["key"])
        df = pd.DataFrame({"key": ["a", "b", "a"], "val": [1, 2, 3]})
        result = rule.apply(df)
        assert len(result) == 2
        assert result["val"].tolist() == [1, 2]

    def test_negative_input_no_duplicates(self) -> None:
        """Verify unique data passes through unchanged."""
        rule = DeduplicateRule(subset=["key"])
        df = pd.DataFrame({"key": ["a", "b", "c"], "val": [1, 2, 3]})
        result = rule.apply(df)
        assert len(result) == 3

    def test_composite_key(self) -> None:
        """Verify deduplication works on composite keys."""
        rule = DeduplicateRule(subset=["k1", "k2"])
        df = pd.DataFrame({"k1": ["a", "a", "a"], "k2": ["x", "x", "y"], "val": [1, 2, 3]})
        result = rule.apply(df)
        assert len(result) == 2
