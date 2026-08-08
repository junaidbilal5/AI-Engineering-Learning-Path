"""
Handles saving and loading conversations.
"""

import json
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent.parent

CHAT_DIR = BASE_DIR / "chats"

CHAT_DIR.mkdir(
    exist_ok=True
)


def save_chat(
    session_id: str,
    history: list[dict],
) -> None:
    """
    Save chat history to disk.
    """

    filepath = CHAT_DIR / f"{session_id}.json"

    with open(
        filepath,
        "w",
        encoding="utf-8",
    ) as file:

        json.dump(
            history,
            file,
            indent=4,
            ensure_ascii=False,
        )


def load_chat(
    session_id: str,
) -> list[dict]:
    """
    Load chat history from disk.
    """

    filepath = CHAT_DIR / f"{session_id}.json"

    if not filepath.exists():
        return []

    with open(
        filepath,
        encoding="utf-8",
    ) as file:

        return json.load(file)


def list_sessions() -> list[str]:
    """
    Return all saved chat session IDs.
    """

    return [
        file.stem
        for file in CHAT_DIR.glob("*.json")
    ]