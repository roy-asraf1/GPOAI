"""
Simple logging wrapper used throughout the backend.

This module exposes a configured logger that writes messages to the
console. For a production deployment you could extend this to write
to files or external logging services. The logger respects the DEBUG
flag defined in the configuration to adjust verbosity.
"""

import logging
from .config_loader import get_settings


def get_logger(name: str) -> logging.Logger:
    """Return a configured logger instance.

    Args:
        name: The logger name, typically `__name__` from the calling module.

    Returns:
        A configured logging.Logger instance.
    """
    settings = get_settings()
    level = logging.DEBUG if settings["DEBUG"] else logging.INFO
    logger = logging.getLogger(name)
    if not logger.handlers:
        handler = logging.StreamHandler()
        formatter = logging.Formatter(
            "[%(asctime)s] [%(levelname)s] %(name)s: %(message)s",
            datefmt="%Y-%m-%d %H:%M:%S",
        )
        handler.setFormatter(formatter)
        logger.addHandler(handler)
        logger.setLevel(level)
    return logger