"""Rule: drop rows with invalid (NaT) parsed dates."""

__all__ = ["DropInvalidDatesRule"]

import pandas as pd

from data_cleaning.core.rules.base import CleaningRule


class DropInvalidDatesRule(CleaningRule):
    """Drop rows where ``Date_parsed`` is NaT (not a valid datetime).

    Requires the ``Date_parsed`` column to exist (created by ``ParseDatesRule``).
    """

    def apply(self, data: pd.DataFrame) -> pd.DataFrame:
        """Drop rows with invalid dates.

        Args:
            data: The input DataFrame containing a ``Date_parsed`` column.

        Returns:
            pd.DataFrame: DataFrame with invalid-date rows removed.
        """
        result = data[data["Date_parsed"].notna()].copy()
        return result
