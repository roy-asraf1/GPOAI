"""
Service for generating reports on existing GPOs.

In this simplified example the service returns a static list of
report entries. A production implementation would query the
database and compute summary statistics.
"""

from typing import List, Dict, Any


def get_reports() -> List[Dict[str, Any]]:
    """Return a static list of GPO report entries."""
    return [
        {
            "id": 1,
            "gpo_id": "abc123",
            "name": "Disable USB",
            "status": "active",
            "scope": "OU=Workstations",
        },
        {
            "id": 2,
            "gpo_id": "def456",
            "name": "Password Policy",
            "status": "inactive",
            "scope": "Domain",
        },
    ]