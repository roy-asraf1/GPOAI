"""
Helper for constructing prompts from templates.

Given a user description, this module loads a prompt template from
the `prompts` directory and inserts the description into the template.
"""

from pathlib import Path

PROMPTS_DIR = Path(__file__).parent / "prompts"


def load_template(name: str) -> str:
    """Load a prompt template file by name."""
    template_path = PROMPTS_DIR / name
    return template_path.read_text()


def build_prompt(description: str) -> str:
    """Build a full prompt for the LLM based on the description."""
    template = load_template("gpo_prompt.txt")
    return template.replace("{{description}}", description)