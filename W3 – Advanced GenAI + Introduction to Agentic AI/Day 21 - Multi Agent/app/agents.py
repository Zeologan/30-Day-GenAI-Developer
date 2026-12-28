import requests

from langchain_core.messages import SystemMessage, HumanMessage

from app.config import (
    get_llm,
    TAVILY_API_KEY
)


def search_web(topic: str) -> str:

    if not TAVILY_API_KEY:
        raise ValueError("Tavily API key is missing")

    url = "https://api.tavily.com/search"

    payload = {
        "api_key": TAVILY_API_KEY,
        "query": topic,
        "search_depth": "basic",
        "max_results": 5
    }

    response = requests.post(
        url,
        json=payload,
        timeout=20
    )

    response.raise_for_status()

    data = response.json()

    results = data.get("results", [])

    if not results:
        return "No research results were found."

    research_data = []

    for index, item in enumerate(results, start=1):

        research_data.append(
            f"""
            Source {index}

            Title: {item.get('title')}

            URL: {item.get('url')}

            Content: {item.get('content')}
            """
        )

    return "\n".join(research_data)


def researcher_agent(state):

    print("\n[Researcher Agent] Started")

    topic = state["topic"]

    # Step 1: Search the internet
    search_results = search_web(topic)

    # Step 2: Initialize LLM
    llm = get_llm()

    # Step 3: Ask LLM to analyze search results
    messages = [

        SystemMessage(
            content="""
            You are an expert research agent.

            Your responsibility is to research a topic
            using the supplied search results.

            Instructions:

            1. Identify important findings.
            2. Extract useful facts.
            3. Identify current trends.
            4. Avoid unsupported claims.
            5. Preserve source URLs.
            6. Clearly mention if information is uncertain.

            Do not invent information.
            """
        ),

        HumanMessage(
            content=f"""
            Research Topic: {topic}

            Search Results:

            {search_results}

            Prepare detailed research findings.
            Include source URLs.
            """
        )
    ]

    # Step 4: Get research analysis
    response = llm.invoke(messages)

    print("[Researcher Agent] Completed")

    # Step 5: Return updated state
    return {
        "research_output": response.content
    }

def summarizer_agent(state):

    print("\n[Summarizer Agent] Started")

    topic = state["topic"]

    research_output = state["research_output"]

    llm = get_llm()

    messages = [

        SystemMessage(
            content="""
            You are an expert research summarizer
            and professional report writer.

            Your responsibility is to convert
            research findings into a clear report.

            Follow this structure:

            1. Title
            2. Executive Summary
            3. Introduction
            4. Key Findings
            5. Current Trends
            6. Opportunities
            7. Challenges
            8. Conclusion
            9. Sources

            Instructions:

            - Use simple professional language.
            - Avoid unnecessary repetition.
            - Do not invent statistics.
            - Preserve source URLs.
            - Clearly distinguish facts from analysis.
            - If evidence is insufficient, say so.
            """
        ),

        HumanMessage(
            content=f"""
            Research Topic: {topic}

            Research Findings:

            {research_output}

            Generate a professional final report.
            """
        )
    ]

    response = llm.invoke(messages)

    print("[Summarizer Agent] Completed")

    return {
        "final_report": response.content
    }