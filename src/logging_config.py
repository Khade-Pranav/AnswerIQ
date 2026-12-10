"""Centralized logging configuration for AnswerIQ."""

import logging
from src.config import Config


def configure_logging():
    """Configure application-wide console logging."""

    level = getattr(
        logging,
        Config.log_level(),
        logging.INFO
    )

    logging.basicConfig(
        level=level,
        format=(
            "%(asctime)s | %(levelname)s | "
            "%(name)s | %(message)s"
        ),
        datefmt="%Y-%m-%d %H:%M:%S"
    )

    return logging.getLogger("AnswerIQ")