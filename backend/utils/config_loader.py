"""
Utility for loading configuration values used across the backend.

This module wraps access to the global settings defined in
`config.py`. Importing `config.py` directly can lead to circular
dependencies in larger projects, so this helper provides a simple
function to retrieve the settings dictionary.
"""

from ..config import get_settings  # type: ignore


def get_config() -> dict:
    """Proxy to the centralised settings loader.

    Returns:
        A dictionary of configuration values.
    """
    return get_settings()