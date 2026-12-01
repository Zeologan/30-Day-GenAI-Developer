from abc import ABC, abstractmethod
import time

from decorators import execution_timer
from exceptions import (
    InvalidAPIKeyError,
    ResponseGenerationError
)


# Abstract base class
class BaseLLMProvider(ABC):

    def __init__(self, model, temperature):

        self.model = model
        self.temperature = temperature

    @abstractmethod
    def generate(self, prompt: str) -> str:
        pass

    @abstractmethod
    def stream(self, prompt: str):
        pass


# Groq provider
class GroqProvider(BaseLLMProvider):

    def __init__(self, model, temperature, api_key=None):

        super().__init__(model, temperature)

        self.api_key = api_key

    @execution_timer
    def generate(self, prompt: str) -> str:

        if not self.api_key:
            raise InvalidAPIKeyError(
                "Groq API key is missing"
            )

        try:
            time.sleep(1)

            return (
                f"Groq generated response for: {prompt}"
            )

        except Exception as error:

            raise ResponseGenerationError(
                "Groq response generation failed"
            ) from error

    def stream(self, prompt: str):

        response = self.generate(prompt)

        for word in response.split():

            yield word + " "


# OpenAI provider
class OpenAIProvider(BaseLLMProvider):

    def __init__(self, model, temperature, api_key=None):

        super().__init__(model, temperature)

        self.api_key = api_key

    @execution_timer
    def generate(self, prompt: str) -> str:

        if not self.api_key:
            raise InvalidAPIKeyError(
                "OpenAI API key is missing"
            )

        time.sleep(1)

        return (
            f"OpenAI generated response for: {prompt}"
        )

    def stream(self, prompt: str):

        response = self.generate(prompt)

        for word in response.split():

            yield word + " "