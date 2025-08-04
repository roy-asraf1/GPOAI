"""
Service responsible for generating GPO JSON from natural language.

This module calls into the AI engine located in the `ai-engine`
package. The wrapper is asynchronous to avoid blocking the FastAPI
event loop while awaiting responses from the LLM.
"""

from typing import Dict, Any

from ai_engine.gpo_generator import generate_json  # type: ignore


async def generate_gpo_json(prompt: str) -> Dict[str, Any]:
    """Generate a GPO JSON structure from a natural language prompt.

    Args:
        prompt: A string describing the desired policy.

    Returns:
        A dictionary representing the generated GPO.
    """
    result = await generate_json(prompt)
    return result