"""Rule: sort output by specified columns."""

__all__ = ["SortOutputRule"]


import pandas as pd

from data_cleaning.core.rules.base import CleaningRule


class SortOutputRule(CleaningRule):
    """Sort the DataFrame by the specified columns and reset the index.

    Attributes:
        by: List of column names to sort by.
    """

    def __init__(self, by: list[str]) -> None:
        """Initialize SortOutputRule.

        Args:
            by: List of column names to sort by.
        """
        self.by = by

    def apply(self, data: pd.DataFrame) -> pd.DataFrame:
        """Sort by specified columns and reset index.

        Args:
            data: The input DataFrame.

        Returns:
            pd.DataFrame: Sorted DataFrame with reset index.
        """
        return data.sort_values(self.by).reset_index(drop=True)
