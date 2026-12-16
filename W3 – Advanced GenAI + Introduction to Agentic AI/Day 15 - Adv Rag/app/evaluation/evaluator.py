
import json
import re

from app.config import llm


def evaluate_answer(
    question,
    context,
    generated_answer,
    expected_answer
):

    prompt = f"""
    You are an expert evaluator for a RAG application.

    Evaluate the generated answer carefully.

    QUESTION:
    {question}

    RETRIEVED CONTEXT:
    {context}

    EXPECTED ANSWER:
    {expected_answer}

    GENERATED ANSWER:
    {generated_answer}

    Evaluate the following metrics.

    1. Groundedness:
       Is the generated answer supported by
       the retrieved context?

    2. Relevance:
       Does the generated answer correctly
       answer the question?

    3. Hallucination:
       Does the answer contain information
       that is not supported by the context?

    Give scores between 0 and 1.

    A higher groundedness and relevance score
    is better.

    A higher hallucination score means
    more unsupported information.

    Return ONLY valid JSON:

    {{
        "groundedness": 0.0,
        "relevance": 0.0,
        "hallucination": 0.0,
        "reason": "Short explanation"
    }}
    """

    response = llm.invoke(prompt)

    response_text = response.content

    # Extract JSON from the LLM response

    match = re.search(
        r"\{.*\}",
        response_text,
        re.DOTALL
    )

    if not match:
        raise ValueError(
            "LLM returned invalid JSON"
        )

    result = json.loads(match.group())

    required_fields = [
        "groundedness",
        "relevance",
        "hallucination",
        "reason"
    ]

    for field in required_fields:

        if field not in result:
            raise ValueError(
                f"Missing evaluation field: {field}"
            )

    # Validate numerical scores

    for metric in [
        "groundedness",
        "relevance",
        "hallucination"
    ]:

        score = float(result[metric])

        if not 0 <= score <= 1:
            raise ValueError(
                f"Invalid score for {metric}"
            )

        result[metric] = score

    return result


def evaluate_retrieval(
    retrieved_sources,
    expected_sources
):

    from app.evaluation.metrics import (
        precision_at_k,
        recall_at_k,
        reciprocal_rank
    )

    return {

        "precision": precision_at_k(
            retrieved_sources,
            expected_sources
        ),

        "recall": recall_at_k(
            retrieved_sources,
            expected_sources
        ),

        "mrr": reciprocal_rank(
            retrieved_sources,
            expected_sources
        )

    }
