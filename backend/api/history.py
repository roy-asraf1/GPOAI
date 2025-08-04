"""
API router for retrieving GPO change history (audit trail).

The history endpoint returns a list of audit records detailing who
performed actions on GPOs and when. In a real implementation these
records would be stored in a database; here we return dummy data for
illustration.
"""

from fastapi import APIRouter
from ..services.history_service import get_history_records

router = APIRouter()


@router.get("/history")
async def history_endpoint() -> list:
    """Return the GPO audit trail.

    Returns:
        A list of audit entries.
    """
    return get_history_records()