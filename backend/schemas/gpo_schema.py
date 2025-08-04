"""
Pydantic schemas for GPO related API operations.

These schemas are used to validate incoming requests and shape
outgoing responses. They are separate from the data models defined
under `backend/models` to decouple persistence concerns from API
contracts.
"""

from pydantic import BaseModel, Field
from typing import Dict, Any, Optional
from uuid import uuid4


class GPOCreateRequest(BaseModel):
    name: str
    description: Optional[str]
    policy: Dict[str, Any]


class GPOResponse(BaseModel):
    id: str = Field(default_factory=lambda: str(uuid4()))
    name: str
    description: Optional[str]
    policy: Dict[str, Any]
    active: bool = True