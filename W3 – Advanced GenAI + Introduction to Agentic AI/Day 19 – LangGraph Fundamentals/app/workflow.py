
from typing import Literal

from langgraph.graph import (
    StateGraph,
    START,
    END
)

from langgraph.checkpoint.memory import InMemorySaver

from app.state import AgentState

from app.nodes import (
    router_node,
    calculator_node,
    general_node
)

# ---------------------------------
# CONDITIONAL ROUTING
# ---------------------------------

def route_question(
    state: AgentState
) -> Literal["calculator", "general"]:

    if state["route"] == "MATH":
        return "calculator"

    return "general"

# ---------------------------------
# BUILD GRAPH
# ---------------------------------

def build_workflow():

    # 1. Create graph builder.
    graph = StateGraph(AgentState)

    # 2. Register nodes.
    graph.add_node("router", router_node)

    graph.add_node(
        "calculator",
        calculator_node
    )

    graph.add_node(
        "general",
        general_node
    )

    # 3. Connect START to router.
    graph.add_edge(START, "router")

    # 4. Add conditional routing.
    graph.add_conditional_edges(
        "router",
        route_question,
        {
            "calculator": "calculator",
            "general": "general"
        }
    )

    # 5. Connect both nodes to END.
    graph.add_edge("calculator", END)
    graph.add_edge("general", END)

    # 6. Add in-memory checkpointing.
    checkpointer = InMemorySaver()

    # 7. Compile graph.
    app = graph.compile(
        checkpointer=checkpointer
    )

    return app

workflow = build_workflow()