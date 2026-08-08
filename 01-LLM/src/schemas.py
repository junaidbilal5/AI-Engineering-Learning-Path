"""
Application data models.
"""

from dataclasses import dataclass


@dataclass
class LLMConfig:
    """
    Configuration for LLM generation.
    """

    model: str = "gemini-flash-latest"

    temperature: float = 0.7

    max_tokens: int = 1000

    top_p: float = 0.95