"""
Service for retrieving GPO history records.

This service would normally query a database for the audit trail.
Here we return a static list to illustrate the expected structure.
"""

from typing import List, Dict


def get_history_records() -> List[Dict[str, str]]:
    """Return a static list of history records."""
    return [
        {
            "id": "1",
            "user": "admin",
            "action": "create",
            "gpo_id": "abc123",
            "timestamp": "2025-08-04T12:00:00Z",
        },
        {
            "id": "2",
            "user": "admin",
            "action": "modify",
            "gpo_id": "abc123",
            "timestamp": "2025-08-04T12:30:00Z",
        },
    ]