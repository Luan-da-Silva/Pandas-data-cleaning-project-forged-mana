"""FastAPI dependency injection providers."""

__all__ = ["get_cleaning_pipeline"]

from fastapi import Depends

from data_cleaning.api.config import Settings, get_settings
from data_cleaning.core.pipeline import CleaningPipeline
from data_cleaning.core.rules.deduplicate import DeduplicateRule
from data_cleaning.core.rules.drop_invalid_dates import DropInvalidDatesRule
from data_cleaning.core.rules.impute_median import ImputeMedianRule
from data_cleaning.core.rules.normalize_numeric import NormalizeNumericRule
from data_cleaning.core.rules.normalize_region_casing import NormalizeRegionCasingRule
from data_cleaning.core.rules.parse_dates import ParseDatesRule
from data_cleaning.core.rules.select_and_rename_columns import SelectAndRenameColumnsRule
from data_cleaning.core.rules.sort_output import SortOutputRule
from data_cleaning.core.rules.strip_whitespace import StripWhitespaceRule


def get_cleaning_pipeline(
    settings: Settings = Depends(get_settings),  # noqa: B008
) -> CleaningPipeline:
    """Build and return the default cleaning pipeline with all rules.

    Args:
        settings: Application settings (unused currently, reserved for future
            rule configuration).

    Returns:
        CleaningPipeline: A pipeline configured with the standard rule set.
    """
    rules = [
        StripWhitespaceRule(),
        NormalizeRegionCasingRule(),
        ParseDatesRule(),
        DropInvalidDatesRule(),
        NormalizeNumericRule(column="Rainfall(mm)", target_column="Rainfall_norm"),
        ImputeMedianRule(column="Rainfall_norm"),
        DeduplicateRule(subset=["Date_parsed", "Region"]),
        SelectAndRenameColumnsRule(
            columns=["Date_parsed", "Region", "Rainfall_norm"],
            rename_map={"Date_parsed": "Date", "Rainfall_norm": "Rainfall(mm)"},
        ),
        SortOutputRule(by=["Date", "Region"]),
    ]
    return CleaningPipeline(rules=rules)
