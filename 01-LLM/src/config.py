"""
Configuration module.

Loads environment variables and validates required settings.
"""

from pathlib import Path
import os

from dotenv import load_dotenv


# src/config.py
# parent.parent -> 01-LLM/
ENV_PATH = Path(__file__).parent.parent / ".env"

load_dotenv(ENV_PATH)


GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")


if not GEMINI_API_KEY:
    raise ValueError(
        "GEMINI_API_KEY is missing. Please check your .env file."
    )
else:
    print("GEMINI_API_KEY loaded successfully.")