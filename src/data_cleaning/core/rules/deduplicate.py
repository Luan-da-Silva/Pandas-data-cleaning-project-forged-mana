"""Rule: remove duplicate rows by composite key."""

__all__ = ["DeduplicateRule"]


import pandas as pd

from data_cleaning.core.rules.base import CleaningRule


class DeduplicateRule(CleaningRule):
    """Remove duplicate rows based on a subset of columns.

    Keeps the first occurrence of each duplicate group.

    Attributes:
        subset: Column names forming the composite deduplication key.
    """

    def __init__(self, subset: list[str]) -> None:
        """Initialize DeduplicateRule.

        Args:
            subset: Column names forming the composite deduplication key.
        """
        self.subset = subset

    def apply(self, data: pd.DataFrame) -> pd.DataFrame:
        """Remove duplicate rows by composite key.

        Args:
            data: The input DataFrame.

        Returns:
            pd.DataFrame: DataFrame with duplicates removed.
        """
        return data.drop_duplicates(subset=self.subset).copy()
