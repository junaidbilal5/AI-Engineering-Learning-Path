"""
Utility functions.
"""

from datetime import datetime
import uuid

from rich.console import Console


console = Console()


def banner() -> None:
    """
    Display application banner.
    """

    console.rule(
        "[bold green]AI Engineering Bootcamp"
    )


def current_time() -> str:
    """
    Return current date and time.
    """

    return datetime.now().strftime(
        "%Y-%m-%d %H:%M:%S"
    )


def create_session_id() -> str:
    """
    Create a unique chat session ID.
    """

    return str(uuid.uuid4())