"""
Global configuration loader for the backend service.

This module centralises configuration values used across the backend.
The values are loaded from environment variables with sensible defaults
so the application can run locally without a complex setup. During
deployment the `.env` file or environment variables can override these
values.
"""

import os
from functools import lru_cache


@lru_cache()
def get_settings() -> dict:
    """Return a dictionary of configuration settings.

    The configuration includes paths to the AI engine, database
    connection details and other runtime flags. Caching ensures the
    values are computed only once.
    """
    return {
        "AI_ENGINE_URL": os.environ.get("AI_ENGINE_URL", "http://localhost:8001"),
        "DATABASE_URL": os.environ.get(
            "DATABASE_URL", "sqlite:///./database/gpoai.db"
        ),
        "SECRET_KEY": os.environ.get("SECRET_KEY", "change-me-in-production"),
        "DEBUG": os.environ.get("DEBUG", "true").lower() == "true",
    }