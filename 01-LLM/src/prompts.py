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



def coding_prompt(
    question: str,
) -> str:
    """
    Build a prompt for coding questions.
    """

    return f"""
You are an expert Python developer.

Explain with:

- clean code
- best practices
- examples

Question:

{question}
""".strip()


def tool_prompt(
    question:str
):

    return f"""

You are an AI assistant.

You have access to tools.

Available tools:

calculator

If you need a tool,
return ONLY JSON.

Format:

{{
"tool":"",
"argument":""
}}


Question:

{question}

"""