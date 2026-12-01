class AIApplicationError(Exception):
    """Base class for exceptions in this application."""
    pass

class InvalidAPIKeyError(AIApplicationError):
    pass

class ModelNotAvailableError(AIApplicationError):
    pass

class ResponseGenerationError(AIApplicationError):
    pass