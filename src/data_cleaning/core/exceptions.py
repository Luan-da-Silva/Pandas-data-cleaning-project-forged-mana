"""Domain exceptions with structured context."""

__all__ = ["CleaningError", "ValidationError"]


class CleaningError(Exception):
    """Raised when a cleaning rule encounters an unrecoverable data issue.

    Attributes:
        message: Human-readable error description.
        rule_name: Name of the rule that raised the error.
    """

    def __init__(self, message: str, rule_name: str = "") -> None:
        """Initialize CleaningError.

        Args:
            message: Human-readable error description.
            rule_name: Name of the rule that raised the error.
        """
        self.message = message
        self.rule_name = rule_name
        super().__init__(f"[{rule_name}] {message}" if rule_name else message)


class ValidationError(Exception):
    """Raised when input data fails validation at the API boundary.

    Attributes:
        message: Human-readable error description.
        field: The field that failed validation.
    """

    def __init__(self, message: str, field: str = "") -> None:
        """Initialize ValidationError.

        Args:
            message: Human-readable error description.
            field: The field that failed validation.
        """
        self.message = message
        self.field = field
        super().__init__(f"[{field}] {message}" if field else message)
