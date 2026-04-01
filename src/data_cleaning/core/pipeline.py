"""Cleaning pipeline — orchestrates rules without type-based dispatch."""

__all__ = ["CleaningPipeline"]


import pandas as pd
import structlog

from data_cleaning.core.exceptions import CleaningError
from data_cleaning.core.rules.base import CleaningRule

logger: structlog.stdlib.BoundLogger = structlog.get_logger(__name__)


class CleaningPipeline:
    """Orchestrate a sequence of cleaning rules applied to a DataFrame.

    Rules are executed in the order provided. No conditional dispatch by
    type is used — each rule is polymorphically invoked via the
    ``CleaningRule.apply`` interface.

    Attributes:
        rules: Ordered list of cleaning rules to execute.
    """

    def __init__(self, rules: list[CleaningRule]) -> None:
        """Initialize CleaningPipeline.

        Args:
            rules: Ordered list of cleaning rules to execute.
        """
        self.rules = rules

    def run(self, data: pd.DataFrame) -> pd.DataFrame:
        """Execute all rules sequentially on the input data.

        Args:
            data: The raw input DataFrame.

        Returns:
            pd.DataFrame: The fully cleaned DataFrame.

        Raises:
            CleaningError: If any rule encounters an unrecoverable error.
        """
        result = data.copy()
        for rule in self.rules:
            logger.debug("rule_started", rule=rule.name)
            try:
                result = rule.apply(result)
            except CleaningError:
                logger.error("rule_failed", rule=rule.name)
                raise
            except Exception as exc:
                logger.error(
                    "rule_unexpected_error",
                    rule=rule.name,
                    error=str(exc),
                )
                raise CleaningError(
                    message=str(exc),
                    rule_name=rule.name,
                ) from exc
            logger.debug(
                "rule_completed",
                rule=rule.name,
                rows=len(result),
            )
        return result
