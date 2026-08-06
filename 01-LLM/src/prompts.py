#"""
#Prompt templates.
#"""
#
#
#def system_prompt() -> str:
#    return (
#        "You are a helpful AI assistant."
#        "Answer clearly and concisely."
#    )
#
#
#def summarize_prompt(text: str) -> str:
#    return f"""
#Summarize the following text.
#
#{text}
#"""
#
#
#def translate_prompt(text: str) -> str:
#    return f"""
#Translate the following text into English.
#
#{text}
#"""


"""
Prompt templates.
"""


def build_chat_prompt(
    history: str,
    question: str,
) -> str:
    return f"""
You are a helpful AI assistant.

Conversation History

{history}

Current User Question

{question}

Answer naturally.
"""