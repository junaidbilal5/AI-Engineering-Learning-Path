"""
Structured output examples.
"""


def person_extraction_prompt(
    text:str
)->str:

    return f"""

Extract person information.

Return ONLY JSON.

Required format:

{{
"name":"",
"age":0,
"city":""
}}


Text:

{text}

"""