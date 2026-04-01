"""Rule: normalize numeric string column to float."""

__all__ = ["NormalizeNumericRule"]

import pandas as pd

from data_cleaning.core.rules.base import CleaningRule


class NormalizeNumericRule(CleaningRule):
    """Normalize a numeric string column to float values.

    Replaces comma decimal separators with periods, strips whitespace,
    and converts to numeric using ``pd.to_numeric`` with ``errors='coerce'``.

    Attributes:
        column: The source column name to normalize.
        target_column: The output column name for the normalized values.
    """

    def __init__(self, column: str, target_column: str) -> None:
        """Initialize NormalizeNumericRule.

        Args:
            column: The source column name to normalize.
            target_column: The output column name for the normalized values.
        """
        self.column = column
        self.target_column = target_column

    def apply(self, data: pd.DataFrame) -> pd.DataFrame:
        """Normalize numeric strings to float values.

        Args:
            data: The input DataFrame.

        Returns:
            pd.DataFrame: DataFrame with a new normalized numeric column.
        """
        result = data.copy()
        series = result[self.column].astype(str).str.replace(",", ".", regex=False)
        series = series.str.strip()
        result[self.target_column] = pd.to_numeric(series, errors="coerce")
        return result
