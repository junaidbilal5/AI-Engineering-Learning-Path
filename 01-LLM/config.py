"""
Configuration module.

Loads environment variables and validates required settings.
"""

from pathlib import Path

from dotenv import load_dotenv

import os

# Load .env
load_dotenv(Path(__file__).parent / ".env")

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

if not GEMINI_API_KEY:
    raise ValueError(
        "GEMINI_API_KEY is missing. Please check your .env file."
    )
else:
    print("GEMINI_API_KEY loaded successfully.")