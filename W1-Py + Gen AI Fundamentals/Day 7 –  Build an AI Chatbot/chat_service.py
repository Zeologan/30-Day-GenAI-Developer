from openai import (
    OpenAI,
    AuthenticationError as SDKAuthenticationError,
    RateLimitError as SDKRateLimitError,
    APIConnectionError,
    APITimeoutError,
    APIStatusError,
    BadRequestError
)

from config import get_llm_config

from exceptions import (
    AuthenticationError,
    RateLimitError,
    ConnectionError,
    ResponseError
)


def create_client():

    config = get_llm_config()

    client = OpenAI(
        api_key=config["api_key"],
        base_url=config["base_url"],
        timeout=30.0,
        max_retries=2
    )

    return client, config


class ChatService:

    def __init__(self):

        self.client, self.config = create_client()

        self.model = self.config["model"]

        self.history = [
            {
                "role": "system",
                "content": (
                    "You are a helpful AI assistant. "
                    "Provide clear, accurate and concise answers."
                )
            }
        ]

    def generate_response(self, user_prompt: str) -> str:

        if not user_prompt.strip():

            raise ValueError("Prompt cannot be empty.")

        # Prepare messages without changing saved history yet.
        messages = self.history + [
            {
                "role": "user",
                "content": user_prompt
            }
        ]

        try:

            response = self.client.chat.completions.create(
                model=self.model,
                messages=messages,
                temperature=0.5
            )

            assistant_message = (
                response.choices[0].message.content
            )

            if not assistant_message:
                raise ResponseError(
                    "The LLM returned an empty response."
                )

            # Update history only after a successful response.
            self.history.extend([
                {
                    "role": "user",
                    "content": user_prompt
                },
                {
                    "role": "assistant",
                    "content": assistant_message
                }
            ])

            return assistant_message

        except SDKAuthenticationError as error:

            raise AuthenticationError(
                "Invalid API key or authentication failed."
            ) from error

        except SDKRateLimitError as error:

            raise RateLimitError(
                "API rate limit exceeded. Try again later."
            ) from error

        except (APIConnectionError, APITimeoutError) as error:

            raise ConnectionError(
                "Unable to connect to the LLM provider."
            ) from error

        except BadRequestError as error:

            raise ResponseError(
                "The provider rejected the request. "
                "Check the model and request parameters."
            ) from error

        except APIStatusError as error:

            raise ResponseError(
                f"LLM provider returned HTTP {error.status_code}."
            ) from error

    def clear_history(self):

        system_message = self.history[0]

        self.history = [system_message]

    def close(self):

        self.client.close()