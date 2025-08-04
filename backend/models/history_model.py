"""
Model definitions for audit trail entries.

History entries record an action performed on a GPO by a user at a
specific time. More fields can be added to capture additional
context such as the previous and new values.
"""

from pydantic import BaseModel
from typing import Optional


class HistoryRecord(BaseModel):
    id: int
    user: str
    action: str
    gpo_id: Optional[str] = None
    timestamp: str