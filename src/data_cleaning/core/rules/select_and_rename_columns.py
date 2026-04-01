"""Rule: select specific columns and rename them."""

__all__ = ["SelectAndRenameColumnsRule"]


import pandas as pd

from data_cleaning.core.rules.base import CleaningRule


class SelectAndRenameColumnsRule(CleaningRule):
    """Select a subset of columns and rename them.

    Attributes:
        columns: List of column names to keep.
        rename_map: Mapping of old column names to new names.
    """

    def __init__(self, columns: list[str], rename_map: dict[str, str]) -> None:
        """Initialize SelectAndRenameColumnsRule.

        Args:
            columns: List of column names to keep.
            rename_map: Mapping of old column names to new names.
        """
        self.columns = columns
        self.rename_map = rename_map

    def apply(self, data: pd.DataFrame) -> pd.DataFrame:
        """Select and rename columns.

        Args:
            data: The input DataFrame.

        Returns:
            pd.DataFrame: DataFrame with selected and renamed columns.
        """
        result = data[self.columns].copy()
        result = result.rename(columns=self.rename_map)
        return result
