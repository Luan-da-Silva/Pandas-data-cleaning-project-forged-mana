"""Rule: parse date strings into datetime objects."""

__all__ = ["ParseDatesRule"]

import pandas as pd

from data_cleaning.core.rules.base import CleaningRule


class ParseDatesRule(CleaningRule):
    """Parse the ``Date`` column into datetime, coercing invalid values to NaT.

    Creates a new ``Date_parsed`` column from the ``Date`` column using
    ``pd.to_datetime`` with ``errors='coerce'``.
    """

    def apply(self, data: pd.DataFrame) -> pd.DataFrame:
        """Parse date strings into datetime objects.

        Args:
            data: The input DataFrame containing a ``Date`` column.

        Returns:
            pd.DataFrame: DataFrame with a new ``Date_parsed`` column.
        """
        result = data.copy()
        result["Date_parsed"] = pd.to_datetime(result["Date"], errors="coerce")
        return result
