
"""Centralized environment configuration for AnswerIQ."""

import os
import math
from pathlib import Path
from dotenv import load_dotenv


PROJECT_ROOT = Path(__file__).resolve().parent.parent

load_dotenv(PROJECT_ROOT / ".env")


class ConfigurationError(ValueError):
    """Raised when an application setting is invalid."""


def get_string(name: str, default: str = "") -> str:
    """Read a string configuration value."""
    return os.getenv(name, default).strip()


def get_int(
    name: str,
    default: int,
    minimum: int,
    maximum: int
) -> int:
    """Read and validate an integer configuration value."""

    try:
        value = int(os.getenv(name, str(default)))
    except ValueError:
        raise ConfigurationError(
            f"{name} must be an integer."
        ) from None

    if not minimum <= value <= maximum:
        raise ConfigurationError(
            f"{name} must be between {minimum} and {maximum}."
        )

    return value


def get_float(
    name: str,
    default: float,
    minimum: float,
    maximum: float
) -> float:
    """Read and validate a floating-point configuration value."""

    try:
        value = float(os.getenv(name, str(default)))
    except ValueError:
        raise ConfigurationError(
            f"{name} must be a valid number."
        ) from None

    if not math.isfinite(value) or not minimum <= value <= maximum:
        raise ConfigurationError(
            f"{name} must be between {minimum} and {maximum}."
        )

    return value


class Config:
    """Central access point for application settings."""

    @staticmethod
    def flask_host():
        return get_string("FLASK_HOST", "127.0.0.1")

    @staticmethod
    def flask_port():
        return get_int("FLASK_PORT", 5000, 1, 65535)

    @staticmethod
    def secret_key():
        return get_string(
            "SECRET_KEY",
            "answeriq-secret-key-production-change"
        )

    @staticmethod
    def gemini_api_key():
        return get_string("GEMINI_API_KEY")

    @staticmethod
    def gemini_model():
        return get_string(
            "GEMINI_MODEL", "gemini-2.5-flash"
        ) or "gemini-2.5-flash"

    @staticmethod
    def retrieval_min_similarity():
        return get_float(
            "RETRIEVAL_MIN_SIMILARITY", 0.25, 0.0, 0.45
        )

    @staticmethod
    def max_retrieval_results():
        return get_int(
            "MAX_RETRIEVAL_RESULTS", 4, 1, 100
        )

    @staticmethod
    def semantic_model(
        default="sentence-transformers/all-MiniLM-L6-v2"
    ):
        return get_string(
            "SEMANTIC_SIMILARITY_MODEL", default
        )

    @staticmethod
    def log_level():
        level = get_string("LOG_LEVEL", "INFO").upper()

        valid_levels = {
            "DEBUG", "INFO", "WARNING",
            "ERROR", "CRITICAL", "NOTSET"
        }

        return level if level in valid_levels else "INFO"
