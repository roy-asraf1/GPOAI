"""
Model definitions for report entries.

A report summarises properties of a GPO such as its status and scope.
"""

from pydantic import BaseModel
from typing import Optional


class ReportEntry(BaseModel):
    id: int
    gpo_id: str
    name: str
    status: str
    scope: Optional[str] = None