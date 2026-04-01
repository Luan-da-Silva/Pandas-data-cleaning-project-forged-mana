"""Abstract base class for all cleaning rules."""

__all__ = ["CleaningRule"]

import abc

import pandas as pd


class CleaningRule(abc.ABC):
    """Abstract base class defining the interface for a data cleaning rule.

    Every concrete cleaning rule must implement the ``apply`` method,
    which receives a DataFrame and returns a transformed DataFrame
    without performing any I/O operations.
    """

    @abc.abstractmethod
    def apply(self, data: pd.DataFrame) -> pd.DataFrame:
        """Apply the cleaning rule to the input data.

        Args:
            data: The input DataFrame to be cleaned.

        Returns:
            pd.DataFrame: The cleaned DataFrame.
        """

    @property
    def name(self) -> str:
        """Return the human-readable name of this rule.

        Returns:
            str: The class name of this rule.
        """
        return self.__class__.__name__
