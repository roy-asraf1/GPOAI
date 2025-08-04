"""
API router for comparing and merging two GPOs.

This endpoint accepts two GPO JSON objects and computes a combined
policy. Differences are resolved by choosing non-conflicting keys
or favouring the second object on collision. For a more advanced
implementation, a diff/merge algorithm with user-defined conflict
resolution rules could be incorporated.
"""

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import Dict, Any
from ..services.merge_service import merge_gpos
from ..utils.logger import get_logger

logger = get_logger(__name__)

router = APIRouter()


class MergeRequest(BaseModel):
    """Data model for the merge request payload."""
    gpo1: Dict[str, Any]
    gpo2: Dict[str, Any]


@router.post("/merge")
async def merge_endpoint(request: MergeRequest) -> dict:
    """Merge two GPOs and return the result.

    Args:
        request: Object containing two GPO dictionaries.

    Returns:
        A dictionary containing the merged GPO.
    """
    logger.debug("Merging two GPOs")
    try:
        merged = merge_gpos(request.gpo1, request.gpo2)
        return {"merged": merged}
    except Exception as exc:
        logger.error(f"Failed to merge GPOs: {exc}")
        raise HTTPException(status_code=500, detail="Unable to merge GPOs")