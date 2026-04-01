"""Tests for CleaningPipeline."""

import pandas as pd
import pytest

from data_cleaning.core.exceptions import CleaningError
from data_cleaning.core.pipeline import CleaningPipeline
from data_cleaning.core.rules.base import CleaningRule


class _UpperCaseRule(CleaningRule):
    """Test rule that uppercases a column."""

    def apply(self, data: pd.DataFrame) -> pd.DataFrame:
        """Apply uppercase to col1."""
        result = data.copy()
        result["col1"] = result["col1"].str.upper()
        return result


class _FailingRule(CleaningRule):
    """Test rule that always raises."""

    def apply(self, data: pd.DataFrame) -> pd.DataFrame:
        """Always fail."""
        msg = "intentional failure"
        raise ValueError(msg)


class TestCleaningPipeline:
    """Test suite for CleaningPipeline."""

    def test_happy_path_runs_rules_in_order(self) -> None:
        """Verify pipeline runs rules sequentially."""
        pipeline = CleaningPipeline(rules=[_UpperCaseRule()])
        df = pd.DataFrame({"col1": ["hello"]})
        result = pipeline.run(df)
        assert result["col1"].iloc[0] == "HELLO"

    def test_negative_input_failing_rule_raises_cleaning_error(self) -> None:
        """Verify pipeline wraps unexpected exceptions in CleaningError."""
        pipeline = CleaningPipeline(rules=[_FailingRule()])
        df = pd.DataFrame({"col1": ["hello"]})
        with pytest.raises(CleaningError):
            pipeline.run(df)

    def test_empty_pipeline(self) -> None:
        """Verify empty pipeline returns data unchanged."""
        pipeline = CleaningPipeline(rules=[])
        df = pd.DataFrame({"col1": ["hello"]})
        result = pipeline.run(df)
        assert result["col1"].iloc[0] == "hello"
