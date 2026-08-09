"""
Application data models.
"""

from dataclasses import dataclass
from pydantic import BaseModel, Field



@dataclass
class LLMConfig:
    """
    Configuration for LLM generation.
    """

    model: str = "gemini-flash-latest"

    temperature: float = 0.7

    max_tokens: int = 1000

    top_p: float = 0.95



class Person(BaseModel):
    """
    Represents extracted person information.
    """

    name: str = Field(
        description="Person name"
    )

    age: int = Field(
        description="Person age"
    )

    city: str = Field(
        description="Person city"
    )