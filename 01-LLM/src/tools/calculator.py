"""
Calculator tool.
"""


def calculate(expression: str) -> float:
    """
    Safely calculate mathematical expressions.
    """

    try:

        result = eval(
            expression,
            {
                "__builtins__": {}
            }
        )

        return float(result)

    except Exception as error:

        raise ValueError(
            f"Invalid calculation: {expression}"
        ) from error