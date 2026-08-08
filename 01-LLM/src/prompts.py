"""
Prompt templates.
"""


def system_prompt() -> str:
    """
    Defines AI behavior.
    """

    return """
You are a senior AI assistant.

Rules:

1. Explain concepts clearly.
2. Use examples.
3. Avoid unnecessary complexity.
4. If unsure, say you do not know.
"""


def chat_prompt(
    history: str,
    question: str,
) -> str:

    return f"""
Conversation:

{history}


User Question:

{question}


Answer:
"""