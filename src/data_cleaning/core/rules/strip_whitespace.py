"""Rule: strip leading/trailing whitespace from all string columns."""

__all__ = ["StripWhitespaceRule"]

import pandas as pd

from data_cleaning.core.rules.base import CleaningRule


class StripWhitespaceRule(CleaningRule):
    """Strip leading and trailing whitespace from all object-dtype columns.

    Converts object columns to string type and applies ``str.strip()``.
    """

    def apply(self, data: pd.DataFrame) -> pd.DataFrame:
        """Strip whitespace from all string columns.

        Args:
            data: The input DataFrame.

        Returns:
            pd.DataFrame: DataFrame with whitespace stripped from string columns.
        """
        result = data.copy()
        for col in result.select_dtypes(include=["object"]).columns:
            result[col] = result[col].astype(str).str.strip()
        return result
