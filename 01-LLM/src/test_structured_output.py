from llm import GeminiClient

from structured_output import (
    person_extraction_prompt,
)


def test_structured_output():

    client = GeminiClient()

    text = """
My name is John.
I am 35 years old.
I live in Berlin.
"""

    prompt = person_extraction_prompt(
        text
    )

    person = client.extract_person(
        prompt
    )

    print(person)


if __name__ == "__main__":
    test_structured_output()