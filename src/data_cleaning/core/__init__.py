"""Core domain logic — pure business rules, zero I/O."""

__all__ = ["CleaningPipeline", "CleaningRule"]

from data_cleaning.core.pipeline import CleaningPipeline
from data_cleaning.core.rules.base import CleaningRule
