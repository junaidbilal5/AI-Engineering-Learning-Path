"""
Available AI tools.
"""


from tools.calculator import calculate



TOOLS = {

    "calculator": calculate

}



def execute_tool(
    tool_name:str,
    argument:str
):

    if tool_name not in TOOLS:

        raise ValueError(
            f"Tool {tool_name} not found"
        )


    tool = TOOLS[tool_name]


    return tool(argument)