from langgraph.graph import StateGraph, START, END

from app.state import ResearchState

from app.agents import (
    researcher_agent,
    summarizer_agent
)


def build_workflow():

    # Step 1: Create graph
    graph = StateGraph(ResearchState)

    # Step 2: Register agents as nodes
    graph.add_node(
        "researcher",
        researcher_agent
    )

    graph.add_node(
        "summarizer",
        summarizer_agent
    )

    # Step 3: Define execution order
    graph.add_edge(
        START,
        "researcher"
    )

    graph.add_edge(
        "researcher",
        "summarizer"
    )

    graph.add_edge(
        "summarizer",
        END
    )

    # Step 4: Compile workflow
    workflow = graph.compile()

    return workflow