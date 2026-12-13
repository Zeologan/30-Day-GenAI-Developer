
from uuid import uuid4

from fastapi import (
    FastAPI,
    UploadFile,
    File,
    Depends
)

from app.auth import authenticate_user

from app.schemas import (
    QuestionRequest,
    QuestionResponse,
    UploadResponse
)

from app.config import create_storage_directories

from app.database import (
    initialize_database,
    save_message,
    get_chat_history
)

from app.services.document_service import (
    upload_and_process_document
)

from app.services.rag_service import ask_question

# Initialize application
create_storage_directories()

initialize_database()

app = FastAPI(
    title="RAG Backend API",
    description="PDF Question Answering using FastAPI and Groq",
    version="1.0.0"
)

# Health endpoint
@app.get("/health")
def health_check():

    return {
        "status": "healthy",
        "message": "RAG API is running"
    }

# Document upload endpoint
@app.post(
    "/documents/upload",
    response_model=UploadResponse
)
async def upload_document(
    file: UploadFile = File(...),
    username: str = Depends(authenticate_user)
):

    result = await upload_and_process_document(
        file=file,
        username=username
    )

    return {
        "message": "Document uploaded and processed successfully",
        **result
    }

# RAG question endpoint
@app.post(
    "/chat/ask",
    response_model=QuestionResponse
)
def question_answer(
    request: QuestionRequest,
    username: str = Depends(authenticate_user)
):

    conversation_id = (
        request.conversation_id or str(uuid4())
    )

    # Save user question
    save_message(
        conversation_id=conversation_id,
        username=username,
        role="user",
        content=request.question
    )

    # Run RAG pipeline
    result = ask_question(
        question=request.question,
        username=username
    )

    # Save AI response
    save_message(
        conversation_id=conversation_id,
        username=username,
        role="assistant",
        content=result["answer"]
    )

    return {
        "conversation_id": conversation_id,
        "question": request.question,
        "answer": result["answer"],
        "sources": result["sources"]
    }

# Get conversation history
@app.get("/chat/{conversation_id}")
def chat_history(
    conversation_id: str,
    username: str = Depends(authenticate_user)
):

    messages = get_chat_history(
        conversation_id=conversation_id,
        username=username
    )

    return {
        "conversation_id": conversation_id,
        "messages": messages
    }