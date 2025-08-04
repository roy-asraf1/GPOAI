"""
Model definitions for Group Policy Objects (GPOs).

These classes represent the data persisted for each policy. For
simplicity we use Pydantic BaseModels here instead of an ORM; in a
real application you might define SQLAlchemy models in this folder.
"""

from pydantic import BaseModel, Field
from typing import Optional, Dict, Any
from uuid import uuid4


class GPO(BaseModel):
    """Represents a Group Policy Object."""
    id: str = Field(default_factory=lambda: str(uuid4()))
    name: str
    description: Optional[str] = None
    policy: Dict[str, Any]
    active: bool = True