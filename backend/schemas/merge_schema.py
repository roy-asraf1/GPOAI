"""
Schemas for merge operations.
"""

from pydantic import BaseModel
from typing import Dict, Any


class MergeRequest(BaseModel):
    gpo1: Dict[str, Any]
    gpo2: Dict[str, Any]


class MergeResponse(BaseModel):
    merged: Dict[str, Any]