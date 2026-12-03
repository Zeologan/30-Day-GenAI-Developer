class LLMError(Exception):
    """Base exception for LLM services."""
    pass

class LLMAuthenticationError(LLMError):
    pass

class LLMRateLimitError(LLMError):
    pass

class LLMConnectionError(LLMError):
    pass

class LLMResponseError(LLMError):
    pass