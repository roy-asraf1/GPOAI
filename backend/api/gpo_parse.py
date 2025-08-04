"""
API router for parsing natural language prompts into GPO JSON.

The endpoint defined here accepts a POST request containing a
string prompt and returns a machine-readable JSON representation
of the requested policy. Internally it delegates the heavy lifting
to the AI engine via the `gpo_generator` service.
"""

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from ..services.gpo_generator import generate_gpo_json
from ..utils.logger import get_logger

logger = get_logger(__name__)

router = APIRouter()


class PromptRequest(BaseModel):
    """Data model for parse request."""
    prompt: str


@router.post("/parse")
async def parse_gpo(request: PromptRequest) -> dict:
    """Parse a natural language description of a policy and return GPO JSON.

    Args:
        request: An object containing the natural language prompt.

    Returns:
        A dictionary containing the generated GPO JSON structure.
    """
    logger.debug(f"Parsing prompt: {request.prompt}")
    if not request.prompt:
        raise HTTPException(status_code=400, detail="Prompt cannot be empty")
    try:
        gpo_json = await generate_gpo_json(request.prompt)
        return {"gpo": gpo_json}
    except Exception as exc:
        logger.error(f"Failed to generate GPO: {exc}")
        raise HTTPException(status_code=500, detail="Unable to generate GPO")