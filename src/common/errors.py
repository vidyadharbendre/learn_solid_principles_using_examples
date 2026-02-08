from __future__ import annotations


class DomainError(Exception):
    """Base exception for domain-level errors.

    Domain errors represent business-rule failures, not programmer mistakes.
    Use these when the inputs or operations violate expected domain constraints.
    """


class ValidationError(DomainError):
    """Raised when input validation fails.

    Examples:
        - Missing required fields
        - Invalid value ranges (e.g., negative radius)
        - Malformed parameters for a shape builder
    """


class NotSupportedError(DomainError):
    """Raised when an operation or type is not supported.

    Examples:
        - A requested shape type is not registered in a factory
        - A principle phase does not implement an optional feature
    """
