"""
Define user-facing exception types for the MSSRB application.

Services raise these exceptions when a confirmed requirement blocks an action.
The terminal boundary catches them and prints clear messages without embedding
business rules in menu code.
"""


class MSSRBError(Exception):
    """Base exception for user-facing MSSRB errors."""


class ValidationError(MSSRBError):
    """Raised when user input violates a confirmed requirement."""


class AuthenticationError(MSSRBError):
    """Raised when login credentials are invalid."""


class NotFoundError(MSSRBError):
    """Raised when a requested record does not exist."""


class ConflictError(MSSRBError):
    """Raised when a request conflicts with an existing booking or record."""


class InsufficientFundsError(MSSRBError):
    """Raised when internal balance or entitlement is insufficient."""


class UnsupportedFeatureError(MSSRBError):
    """Raised for explicitly out-of-scope features."""
