"""
Utility functions.
"""

from datetime import datetime


def banner() -> None:
    print("=" * 60)
    print(" AI Engineering Bootcamp ")
    print("=" * 60)


def current_time() -> str:
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")