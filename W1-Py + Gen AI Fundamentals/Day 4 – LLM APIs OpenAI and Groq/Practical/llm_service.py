import os

from dotenv import load_dotenv
from openai import (
    OpenAI,
    AuthenticationError,
    RateLimitError,
    APIConnectionError,
    APITimeoutError,
    APIStatusError,
    BadRequestError
)

from exceptions import (
    LLMAuthenticationError,
    LLMRateLimitError,
    LLMConnectionError,
    LLMResponseError
)

load_dotenv()

class LLMService:

    def __init__(self, provider: str = "groq"):

        self.provider = provider.lower()

        if self.provider == "groq":

            api_key = os.getenv("GROQ_API_KEY")

            self.model = os.getenv("GROQ_MODEL")

            base_url = "https://api.groq.com/openai/v1"

        elif self.provider == "openai":

            api_key = os.getenv("OPENAI_API_KEY")

            self.model = os.getenv("OPENAI_MODEL")

            base_url = None

        else:

            raise ValueError(
                f"Unsupported provider: {provider}"
            )

        if not api_key:
            raise LLMAuthenticationError(
                f"{self.provider} API key is missing"
            )

        if not self.model:
            raise ValueError(
                f"{self.provider} model is not configured"
            )

        client_config = {
            "api_key": api_key
        }

        if base_url:
            client_config["base_url"] = base_url

        self.client = OpenAI(**client_config)

        self.conversation_history = [

            {
                "role": "system",
                "content": "You are a helpful AI assistant."
            }

        ]

    def generate_response(
        self,
        prompt: str,
        temperature: float = 0.7
    ) -> dict:

        self.conversation_history.append({

            "role": "user",
            "content": prompt

        })

        try:

            response = self.client.chat.completions.create(

                model=self.model,

                messages=self.conversation_history,

                temperature=temperature

            )

            answer = response.choices[0].message.content

            if not answer:
                raise LLMResponseError(
                    "LLM returned an empty response"
                )

            self.conversation_history.append({

                "role": "assistant",
                "content": answer

            })

            return {

                "provider": self.provider,

                "model": self.model,

                "response": answer,

                "usage": {

                    "input_tokens": response.usage.prompt_tokens,

                    "output_tokens": response.usage.completion_tokens,

                    "total_tokens": response.usage.total_tokens

                }

            }

        except AuthenticationError as error:

            raise LLMAuthenticationError(
                "Invalid API credentials"
            ) from error

        except RateLimitError as error:

            raise LLMRateLimitError(
                "API rate limit exceeded"
            ) from error

        except (APITimeoutError, APIConnectionError) as error:

            raise LLMConnectionError(
                "Unable to connect to LLM provider"
            ) from error

        except BadRequestError as error:

            raise LLMResponseError(
                "Invalid LLM request or model configuration"
            ) from error

        except APIStatusError as error:

            raise LLMResponseError(
                f"LLM provider returned status {error.status_code}"
            ) from error

        except LLMResponseError:

            raise

        except Exception as error:

            raise LLMResponseError(
                "Unexpected LLM response error"
            ) from error

    def clear_history(self):

        self.conversation_history = [

            {
                "role": "system",
                "content": "You are a helpful AI assistant."
            }

        ]

    def close(self):

        self.client.close()