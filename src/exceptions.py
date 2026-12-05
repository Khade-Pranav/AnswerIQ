"""Centralized application exceptions for AnswerIQ."""


class AnswerIQError(Exception):
    """Base exception for AnswerIQ application errors."""

    pass


class HistoryError(AnswerIQError):
    """Base exception for history persistence errors."""

    pass


class HistoryReadError(HistoryError):
    """Raised when evaluation history cannot be read."""

    pass


class HistoryWriteError(HistoryError):
    """Raised when evaluation history cannot be saved."""

    pass