
from cachetools import TTLCache

# Maximum 1,000 cached entries.
# Each entry expires after 5 minutes.
answer_cache = TTLCache(
    maxsize=1000,
    ttl=300
)


def normalize_question(question: str) -> str:
    return " ".join(question.lower().strip().split())


def get_cache_key(user_id: int, question: str) -> tuple:
    normalized_question = normalize_question(question)

    return user_id, normalized_question


def get_cached_answer(user_id: int, question: str):
    key = get_cache_key(user_id, question)

    return answer_cache.get(key)


def set_cached_answer(
    user_id: int,
    question: str,
    answer: str,
    sources: list
):
    key = get_cache_key(user_id, question)

    answer_cache[key] = {
        "answer": answer,
        "sources": sources
    }


def clear_user_cache(user_id: int):
    """
    Remove cached answers belonging to one user.
    Call this when that user's documents change.
    """

    keys_to_delete = [
        key
        for key in answer_cache.keys()
        if key[0] == user_id
    ]

    for key in keys_to_delete:
        del answer_cache[key]



import asyncio

from tenacity import (
    retry,
    stop_after_attempt,
    wait_exponential,
    retry_if_exception,
)


def is_retryable_error(error: Exception) -> bool:
    """
    Retry temporary server, rate-limit,
    connection and timeout failures.
    """

    status_code = getattr(error, "status_code", None)

    if status_code in (408, 429, 500, 502, 503, 504):
        return True

    return isinstance(
        error,
        (
            TimeoutError,
            ConnectionError,
            asyncio.TimeoutError
        )
    )


@retry(
    retry=retry_if_exception(is_retryable_error),
    stop=stop_after_attempt(3),
    wait=wait_exponential(
        multiplier=1,
        min=1,
        max=8
    ),
    reraise=True
)
async def call_llm_with_retry(prompt):
    """
    Call the LLM with a timeout.
    Retry temporary failures up to 3 attempts.
    """

    from app.config import llm

    response = await asyncio.wait_for(
        llm.ainvoke(prompt),
        timeout=30
    )

    return response



def extract_token_usage(response):
    """
    Extract token counts from LangChain AIMessage.
    """

    usage = getattr(response, "usage_metadata", None)

    if usage:
        return {
            "prompt_tokens": usage.get("input_tokens", 0),
            "completion_tokens": usage.get("output_tokens", 0),
            "total_tokens": usage.get("total_tokens", 0),
        }

    metadata = getattr(response, "response_metadata", {}) or {}
    usage = metadata.get("token_usage", {}) or {}

    return {
        "prompt_tokens": usage.get("prompt_tokens", 0),
        "completion_tokens": usage.get("completion_tokens", 0),
        "total_tokens": usage.get("total_tokens", 0),
    }


def estimate_tokens(text: str) -> int:
    """
    Rough fallback estimate.
    This is not provider-reported token usage.
    """

    return max(1, len(text) // 4)


def save_usage(
    db,
    user_id: int,
    prompt_tokens: int,
    completion_tokens: int,
    latency_ms: float,
    cached: bool = False
):
    from app.models import UsageLog

    log = UsageLog(
        user_id=user_id,
        prompt_tokens=prompt_tokens,
        completion_tokens=completion_tokens,
        total_tokens=prompt_tokens + completion_tokens,
        latency_ms=latency_ms,
        cached=cached
    )

    db.add(log)
    db.commit()
