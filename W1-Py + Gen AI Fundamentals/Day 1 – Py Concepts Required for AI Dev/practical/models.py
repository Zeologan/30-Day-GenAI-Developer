from pydantic import BaseModel, Field
from typing import Literal


class AIRequest(BaseModel):

    prompt : str = Field(
        min_length=3,
        description="User prompt"
    )

    provider : Literal["openai", "groq"] = "groq"

    model : str = "llama-3.3"

    temperature : float = Field(
        default=0.7,
        ge=0,
        le=2,
    )

request = AIRequest(
    prompt="Explain Python decorators",
    provider="groq",
    temperature=0.8
)

print(request.model_dump())