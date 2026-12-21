
import json

from langchain_core.messages import (
    SystemMessage,
    HumanMessage,
    ToolMessage
)

from app.config import llm

from app.tools import (
    calculator,
    get_weather
)


# Available tools.
tools = [
    calculator,
    get_weather
]

# Map tool names to actual Python functions.
tool_map = {
    "calculator": calculator,
    "get_weather": get_weather
}

# Give tool definitions to the LLM.
llm_with_tools = llm.bind_tools(tools)


SYSTEM_PROMPT = """
You are a helpful AI assistant.

You have access to two tools:

1. calculator:
   Use it for mathematical calculations.

2. get_weather:
   Use it to retrieve current weather information.

Instructions:

- Select a tool when the user needs its functionality.
- Do not invent calculator results.
- Do not invent current weather information.
- Use tool results to generate your final answer.
- If a tool returns an error, explain the problem.
- If no tool is needed, answer normally.
"""


def run_agent(user_question: str, max_iterations: int = 5):
    """
    Execute the agent decision and tool execution loop.
    """

    messages = [
        SystemMessage(content=SYSTEM_PROMPT),
        HumanMessage(content=user_question)
    ]

    for iteration in range(max_iterations):

        # 1. Ask LLM to decide what to do.
        response = llm_with_tools.invoke(messages)

        # Save the LLM response in agent state.
        messages.append(response)

        # 2. Check whether the LLM requested tools.
        tool_calls = response.tool_calls

        # No tool requested means the LLM has finished.
        if not tool_calls:
            return response.content

        # 3. Execute each requested tool.
        for tool_call in tool_calls:

            tool_name = tool_call["name"]
            tool_args = tool_call["args"]
            tool_call_id = tool_call["id"]

            if tool_name not in tool_map:
                tool_result = json.dumps({
                    "error": "Unknown tool requested"
                })

            else:
                try:
                    selected_tool = tool_map[tool_name]

                    tool_result = selected_tool.invoke(
                        tool_args
                    )

                except Exception:
                    tool_result = json.dumps({
                        "error": "Tool execution failed"
                    })

            # 4. Send tool result back to the LLM.
            messages.append(
                ToolMessage(
                    content=str(tool_result),
                    tool_call_id=tool_call_id
                )
            )

    return "Agent stopped: maximum tool iterations reached."
