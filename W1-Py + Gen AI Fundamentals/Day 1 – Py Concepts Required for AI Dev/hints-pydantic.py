# Without type hints:
def calculate_tokens(text):
    return len(text.split())


# With type hints: 
def calculate_tokens(text: str) -> int:
    return len(text.split())

from typing import List, Dict, Optional

def process_documents(
    documents: List[str]
) -> Dict[str, int]:

    return {
        doc: len(doc)
        for doc in documents
    }


def get_model(model_name: Optional[str] = None) -> str:
    return model_name or "default-model"


# B. Pydantic 
from pydantic import BaseModel, Field


class AIRequest(BaseModel):

    prompt: str = Field(min_length=3)

    model: str = "llama-3.3"

    temperature: float = Field(
        default=0.7,
        ge=0,
        le=2
    )


request = AIRequest(
    prompt="Explain artificial intelligence",
    temperature=0.8
)

print(request.model_dump())