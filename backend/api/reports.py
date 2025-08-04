"""
API router for generating GPO reports.

Reports provide an overview of current policies including their
status, scope and type. They can be filtered or exported to
various formats. This simple implementation returns static data
designed to illustrate the expected structure.
"""

from fastapi import APIRouter
from typing import List, Dict, Any
from ..services.report_service import get_reports

router = APIRouter()


@router.get("/reports")
async def reports_endpoint() -> List[Dict[str, Any]]:
    """Return an overview of GPOs and their statuses."""
    return get_reports()