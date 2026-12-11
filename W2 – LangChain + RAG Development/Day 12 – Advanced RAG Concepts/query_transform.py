
from llm_service import generate_response

def generate_query_variations(query: str):

    prompt = f"""
    Generate 3 different search queries for the
    following user question.

    Keep the original meaning.
    Return only the queries, one per line.
    Do not add numbering or explanations.

    User question:
    {query}
    """

    response = generate_response(prompt)

    queries = [
        line.strip("- ").strip()
        for line in response.splitlines()
        if line.strip()
    ]

    return [query] + queries[:3]