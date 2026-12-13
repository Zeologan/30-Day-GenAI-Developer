
from pydantic import BaseModel, Field
from typing import Optional

class QuestionRequest(BaseModel):

    question: str = Field(
        min_length=1,
        max_length=2000,
        description="Question to ask about uploaded PDFs"
    )

    conversation_id: Optional[str] = Field(
        default=None,
        max_length=64
    )

class QuestionResponse(BaseModel):

    conversation_id: str

    question: str

    answer: str

    sources: list[dict]

class UploadResponse(BaseModel):

    message: str

    document_id: str

    file_name: str

    total_chunks: int