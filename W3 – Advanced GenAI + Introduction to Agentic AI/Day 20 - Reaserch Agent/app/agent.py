from langchain_core.messages import SystemMessage

from langgraph.graph import START, END, StateGraph
from langgraph.prebuilt import ToolNode, tools_condition
from langgraph.checkpoint.memory import InMemorySaver

from app.config import get_llm
from app.state import AgentState

from app.tools import (
    search_web,
    calculator,
    submit_purchase_request
)


SYSTEM_PROMPT = """
You are a helpful research assistant.

Your responsibilities:

1. Understand the user's request.
2. Use search_web for online research.
3. Use calculator for mathematical calculations.
4. Use submit_purchase_request only when the user
   explicitly requests a purchase request.
5. Never claim that a sensitive action succeeded
   unless the tool confirms it.
6. Explain results clearly and accurately.
7. If tool execution fails, explain the issue.
8. Do not invent search results or calculations.

IMPORTANT:
The submit_purchase_request tool requires human approval.
Never attempt to bypass its approval process.
"""


tools = [
    search_web,
    calculator,
    submit_purchase_request
]


def assistant_node(state: AgentState):

    llm = get_llm()

    llm_with_tools = llm.bind_tools(tools)

    messages = [
        SystemMessage(content=SYSTEM_PROMPT)
    ] + state["messages"]

    response = llm_with_tools.invoke(messages)

    return {
        "messages": [response]
    }


def build_agent():

    graph = StateGraph(AgentState)

    # LLM decision-making node
    graph.add_node(
        "assistant",
        assistant_node
    )

    # Tool execution node
    graph.add_node(
        "tools",
        ToolNode(
            tools,
            handle_tool_errors=True
        )
    )

    # Starting point
    graph.add_edge(
        START,
        "assistant"
    )

    # Decide whether to execute a tool or finish
    graph.add_conditional_edges(
        "assistant",
        tools_condition
    )

    # After tool execution, return to the LLM
    graph.add_edge(
        "tools",
        "assistant"
    )

    # Compile with memory
    checkpointer = InMemorySaver()

    agent = graph.compile(
        checkpointer=checkpointer
    )

    return agent