"""Rule: normalize region column to title case."""

__all__ = ["NormalizeRegionCasingRule"]

import pandas as pd

from data_cleaning.core.rules.base import CleaningRule


class NormalizeRegionCasingRule(CleaningRule):
    """Normalize the ``Region`` column to title case.

    Applies ``str.title()`` to standardize casing (e.g. ``"south"`` becomes
    ``"South"``).
    """

    def apply(self, data: pd.DataFrame) -> pd.DataFrame:
        """Normalize region casing to title case.

        Args:
            data: The input DataFrame containing a ``Region`` column.

        Returns:
            pd.DataFrame: DataFrame with normalized region casing.
        """
        result = data.copy()
        if "Region" in result.columns:
            result["Region"] = result["Region"].astype(str).str.title()
        return result
