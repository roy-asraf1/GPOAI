"""
Wrapper for executing prompts against the local LLM.

The AI engine exposes functions that return JSON structures based on
natural language descriptions. The main entry point `generate_json`
wraps the asynchronous call to the Ollama model client. It builds
a prompt using the template defined in `prompt_builder` and then
parses the response into Python data.
"""

import json
from typing import Dict, Any

from .prompt_builder import build_prompt
from .ollama_client import query_model


async def generate_json(description: str) -> Dict[str, Any]:
    """Generate GPO JSON for a given description using the LLM.

    Args:
        description: Natural language description of the desired policy.

    Returns:
        A dictionary representing the policy as JSON.
    """
    prompt = build_prompt(description)
    # Ask the LLM to generate JSON. In a real implementation the
    # response would be parsed. We provide a stub fallback.
    response_text = await query_model(prompt)
    try:
        data = json.loads(response_text)
    except json.JSONDecodeError:
        # Fallback to a simple dict if the model did not return JSON
        data = {"description": description, "llm_output": response_text}
    return data