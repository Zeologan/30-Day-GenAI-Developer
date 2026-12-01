from pydantic import BaseModel, Field


class ChatRequest(BaseModel):

    prompt: str = Field(
        min_length=3,
        max_length=5000
    )

    model: str = "openai/gpt-oss-20b"


class ChatResponse(BaseModel):

    success: bool

    prompt: str

    response: str

    model: str