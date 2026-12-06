import os
from dotenv import load_dotenv

load_dotenv()


def get_llm_config():

    provider = os.getenv(
        "LLM_PROVIDER",
        "groq"
    ).lower()

    if provider == "groq":

        api_key = os.getenv("GROQ_API_KEY")
        model = os.getenv("GROQ_MODEL")

        base_url = "https://api.groq.com/openai/v1"

    elif provider == "openai":

        api_key = os.getenv("OPENAI_API_KEY")
        model = os.getenv("OPENAI_MODEL")

        base_url = None

    else:

        raise ValueError(
            "Unsupported provider. Choose groq or openai."
        )

    if not api_key:
        raise ValueError(
            f"API key missing for provider: {provider}"
        )

    if not model:
        raise ValueError(
            f"Model name missing for provider: {provider}"
        )

    return {
        "provider": provider,
        "api_key": api_key,
        "model": model,
        "base_url": base_url
    }