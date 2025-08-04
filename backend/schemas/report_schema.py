"""
Schemas for report operations.
"""

from pydantic import BaseModel
from typing import Optional


class Report(BaseModel):
    id: int
    gpo_id: str
    name: str
    status: str
    scope: Optional[str] = None