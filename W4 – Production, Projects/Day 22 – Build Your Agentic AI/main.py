import os
from typing import TypedDict

from dotenv import load_dotenv
from tavily import TavilyClient

from langchain_groq import ChatGroq

from langgraph.graph import (
    StateGraph,
    START,
    END
)

load_dotenv()


# initialize the Groq LLM.
def initialize_llm():

    llm = ChatGroq(
        model=os.getenv("GROQ_MODEL"),
        temperature=0.2,
        max_tokens=3000
    )

    return llm

# Initialize Tavily 
def initialize_search_client():

    client = TavilyClient(
        api_key=os.getenv("TAVILY_API_KEY")
    )

    return client

# Create the instances 
llm = initialize_llm()

search_client = initialize_search_client()


# state schema using TypedDict 
class ResearchState(TypedDict):

    topic: str

    research_data: str

    summary: str

    final_report: str

    sources: list


# Build Research Agent 
def research_agent(state: ResearchState):

    print("\n Research Agent Started...")

    topic = state["topic"]

    # Search the internet
    response = search_client.search(
        query=topic,
        search_depth="advanced",
        max_results=5
    )

    research_results = response["results"]

    research_data = ""
    sources = []

    for index, result in enumerate(
        research_results,
        start=1
    ):

        title = result.get("title", "")

        content = result.get("content", "")

        url = result.get("url", "")

        research_data += f"""
        Research {index}

        Title: {title}

        Content: {content}

        Source: {url}

        """

        if url:
            sources.append(url)

    print("Research completed!")

    return {
        "research_data": research_data,
        "sources": sources
    }


# Build Summarizer Agent 
def summarizer_agent(state: ResearchState):

    print("\n Summarizer Agent Started...")

    topic = state["topic"]

    research_data = state["research_data"]

    prompt = f"""
    You are an expert research analyst.

    Analyze the research findings below.

    Research Topic:
    {topic}

    Research Findings:
    {research_data}

    Instructions:

    1. Identify the important findings.
    2. Remove duplicate information.
    3. Identify major trends.
    4. Explain important opportunities.
    5. Identify challenges.
    6. Do not invent facts.
    7. Use only the supplied research findings.

    Generate a clear and concise summary.
    """

    response = llm.invoke(prompt)

    summary = response.content

    print("Summarization completed!")

    return {
        "summary": summary
    }


# Build Final Report Generator 
def generate_report(state: ResearchState):

    print("\n Generating Final Report...")

    topic = state["topic"]

    summary = state["summary"]

    sources = state["sources"]

    source_text = "\n".join(
        f"- {url}" for url in sources
    )

    prompt = f"""
    You are a professional research report writer.

    Generate a structured research report.

    Topic:
    {topic}

    Research Summary:
    {summary}

    Source URLs:
    {source_text}

    Follow this structure:

    # Research Report

    ## 1. Introduction

    ## 2. Key Findings

    ## 3. Major Trends

    ## 4. Opportunities

    ## 5. Challenges

    ## 6. Conclusion

    ## 7. References

    Important:
    - Use clear professional language.
    - Do not invent statistics.
    - Do not create fake references.
    - Include only the supplied source URLs.
    """

    response = llm.invoke(prompt)

    final_report = response.content

    return {
        "final_report": final_report
    }



# Create LangGraph workflow 

# Step 1: Create graph
workflow = StateGraph(ResearchState)

# Step 2: Register agents as nodes
workflow.add_node(
    "research",
    research_agent
)

workflow.add_node(
    "summarize",
    summarizer_agent
)

workflow.add_node(
    "report",
    generate_report
)

# Step 3: Define execution order
workflow.add_edge(
    START,
    "research"
)

workflow.add_edge(
    "research",
    "summarize"
)

workflow.add_edge(
    "summarize",
    "report"
)

workflow.add_edge(
    "report",
    END
)

app = workflow.compile()

def run_research_assistant():

    print("=" * 60)
    print("       AI RESEARCH ASSISTANT")
    print("=" * 60)

    topic = input(
        "\nEnter your research topic: "
    ).strip()

    if not topic:
        print("Please enter a valid research topic.")
        return

    # Initial State
    initial_state = {
        "topic": topic,
        "research_data": "",
        "summary": "",
        "final_report": "",
        "sources": []
    }

    try:

        # Execute LangGraph
        result = app.invoke(initial_state)

        final_report = result["final_report"]

        # Create reports directory
        os.makedirs("reports", exist_ok=True)

        # Save report
        with open(
            "reports/research_report.md",
            "w",
            encoding="utf-8"
        ) as file:

            file.write(final_report)

        print("\nResearch completed successfully!")

        print("\nFinal Report:")
        print("=" * 60)

        print(final_report)

        print("\nReport saved at:")
        print("reports/research_report.md")

    except Exception as error:

        print(f"\nApplication Error: {error}")


if __name__ == "__main__":

    run_research_assistant()