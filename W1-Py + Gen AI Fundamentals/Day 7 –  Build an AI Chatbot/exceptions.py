class ChatbotError(Exception):
    """Base exception for chatbot errors."""


class AuthenticationError(ChatbotError):
    """Invalid or missing API credentials."""


class RateLimitError(ChatbotError):
    """Provider rate limit exceeded."""


class ConnectionError(ChatbotError):
    """Unable to connect to the LLM provider."""


class ResponseError(ChatbotError):
    """Unexpected or invalid LLM response."""