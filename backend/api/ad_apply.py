"""
API router for applying a GPO to an Active Directory environment.

This module is a placeholder for integration with Windows Server
environments. In a production deployment the service would interact
with PowerShell scripts or other management tools to push policies to
domain controllers. The endpoint is intentionally left unimplemented
until further requirements are defined.
"""

from fastapi import APIRouter, HTTPException

router = APIRouter()


@router.post("/apply")
async def apply_gpo():
    """Apply a GPO to Active Directory (not implemented)."""
    raise HTTPException(
        status_code=501,
        detail="Applying GPOs to AD is not implemented in this example",
    )