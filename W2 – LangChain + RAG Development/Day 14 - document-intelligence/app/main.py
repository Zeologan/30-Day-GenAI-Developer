
from uuid import uuid4

from fastapi import (FastAPI, UploadFile, File, Depends, HTTPException)

from app.auth import authenticate_user
from app.schemas import BatchUploadResponse, UploadedDocument, QuestionRequest, QuestionResponse
from app.config import create_storage_directories
from app.database import ( initialize_database, save_message, get_chat_history)

from app.services.document_service import ( upload_and_process_document)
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
@app.post("/documents/upload", response_model=BatchUploadResponse)
async def upload_documents(
    files: list[UploadFile] = File(...),
    username: str = Depends(authenticate_user)
):
    if not files:
        raise HTTPException(
            status_code=400,
            detail="Please upload at least one PDF."
        )

    uploaded_documents = []

    for file in files:
        result = await upload_and_process_document(
            file=file,
            username=username
        )

        uploaded_documents.append(
            UploadedDocument(
                document_id=result["document_id"],
                file_name=result["file_name"],
                total_chunks=result["total_chunks"]
            )
        )

    return BatchUploadResponse(
        message="Documents uploaded and processed successfully.",
        documents=uploaded_documents
    )

# RAG question endpoint
@app.post("/chat/ask", response_model=QuestionResponse)
async def chat_with_documents(
    request: QuestionRequest,
    username: str = Depends(authenticate_user)
):

    conversation_id = (
        request.conversation_id or str(uuid4())
    )

    # 1. Fetch earlier conversation messages.
    history = get_chat_history(
        conversation_id=conversation_id,
        username=username
    )

    history = [
        dict(message)
        for message in history
    ]

    # 2. Save the current user question.
    save_message(
        conversation_id=conversation_id,
        username=username,
        role="user",
        content=request.question
    )

    # 3. Retrieve documents and generate the answer.
    try:

        result = ask_question(
            question=request.question,
            username=username,
            conversation_history=history
        )

    except Exception:
        raise HTTPException(
            status_code=502,
            detail="Unable to generate an answer. Please try again."
        )

    # 4. Save the assistant response.
    save_message(
        conversation_id=conversation_id,
        username=username,
        role="assistant",
        content=result["answer"]
    )

    # 5. Return answer, sources and conversation ID.
    return QuestionResponse(
        conversation_id=conversation_id,
        question=request.question,
        answer=result["answer"],
        sources=result["sources"]
    )
    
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