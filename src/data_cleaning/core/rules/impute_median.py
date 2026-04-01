"""Rule: impute missing values with column median."""

__all__ = ["ImputeMedianRule"]

import pandas as pd

from data_cleaning.core.rules.base import CleaningRule


class ImputeMedianRule(CleaningRule):
    """Impute missing (NaN) values in a numeric column with the column median.

    Attributes:
        column: The column name to impute.
    """

    def __init__(self, column: str) -> None:
        """Initialize ImputeMedianRule.

        Args:
            column: The column name to impute.
        """
        self.column = column

    def apply(self, data: pd.DataFrame) -> pd.DataFrame:
        """Impute missing values with the column median.

        Args:
            data: The input DataFrame.

        Returns:
            pd.DataFrame: DataFrame with missing values imputed.
        """
        result = data.copy()
        median_value = result[self.column].median()
        result[self.column] = result[self.column].fillna(median_value)
        return result
