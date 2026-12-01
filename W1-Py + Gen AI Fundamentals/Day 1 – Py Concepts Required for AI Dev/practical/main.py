from models import AIRequest
from providers import GroqProvider, OpenAIProvider

from exceptions import (
    InvalidAPIKeyError,
    AIApplicationError
)


def get_provider(request: AIRequest):

    if request.provider == "groq":

        return GroqProvider(
            model=request.model,
            temperature=request.temperature,
            api_key="demo-groq-key"
        )

    elif request.provider == "openai":

        return OpenAIProvider(
            model=request.model,
            temperature=request.temperature,
            api_key="demo-openai-key"
        )


def process_request(request: AIRequest) -> dict:

    provider = get_provider(request)

    response = provider.generate(request.prompt)

    return {
        "provider": request.provider,
        "model": request.model,
        "response": response
    }


def process_multiple_requests(requests: list[AIRequest]) -> list[dict]:

    return [
        process_request(request)
        for request in requests
    ]


def main():

    try:

        requests = [

            AIRequest(
                prompt="Explain Python OOP",
                provider="groq"
            ),

            AIRequest(
                prompt="Explain RAG architecture",
                provider="openai"
            )

        ]

        results = process_multiple_requests(requests)

        for result in results:
            print("\n", result)

    except InvalidAPIKeyError as error:

        print(f"Authentication error: {error}")

    except AIApplicationError as error:

        print(f"AI application error: {error}")

    except Exception as error:

        print(f"Unexpected error: {error}")


if __name__ == "__main__":
    main()