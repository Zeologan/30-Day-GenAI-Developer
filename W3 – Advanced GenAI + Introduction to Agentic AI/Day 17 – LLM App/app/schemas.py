
from pydantic import BaseModel, EmailStr, Field


# REGISTRATION

class UserCreate(BaseModel):

    email: EmailStr

    password: str = Field(
        min_length=8,
        max_length=128
    )


# USER RESPONSE

class UserResponse(BaseModel):

    id: int

    email: EmailStr

    role: str

    model_config = {
        "from_attributes": True
    }


# TOKEN RESPONSE

class TokenResponse(BaseModel):

    access_token: str

    token_type: str


# CHAT REQUEST

class ChatRequest(BaseModel):

    question: str = Field(
        min_length=1,
        max_length=4000
    )


# CHAT RESPONSE

class ChatResponse(BaseModel):

    answer: str

    sources: list[str]
