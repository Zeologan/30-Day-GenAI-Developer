
from fastapi import APIRouter, Depends, HTTPException

from sqlalchemy.orm import Session

from app.database import get_db

from app.models import User, ChatHistory

from app.schemas import ChatRequest

from app.dependencies import get_current_user

from app.rag_service import ask_user_question


router = APIRouter(
    prefix="/chat",
    tags=["Chat"]
)


# ASK QUESTION

@router.post("/ask")
def ask_question(

    request: ChatRequest,

    current_user: User = Depends(
        get_current_user
    ),

    db: Session = Depends(get_db)

):

    question = request.question.strip()

    if not question:

        raise HTTPException(
            status_code=400,
            detail="Question cannot be empty"
        )

    # RAG retrieval uses authenticated user ID

    result = ask_user_question(
        user_id=current_user.id,
        question=question
    )

    # Save user question

    user_message = ChatHistory(

        user_id=current_user.id,

        role="user",

        content=question

    )

    db.add(user_message)

    # Save assistant response

    assistant_message = ChatHistory(

        user_id=current_user.id,

        role="assistant",

        content=result["answer"]

    )

    db.add(assistant_message)

    db.commit()

    return {

        "question": question,

        "answer": result["answer"],

        "sources": result["sources"]

    }


# GET CHAT HISTORY

@router.get("/history")
def get_chat_history(

    current_user: User = Depends(
        get_current_user
    ),

    db: Session = Depends(get_db)

):

    history = db.query(ChatHistory).filter(

        ChatHistory.user_id == current_user.id

    ).order_by(

        ChatHistory.created_at.asc()

    ).limit(200).all()

    return [

        {

            "id": message.id,

            "role": message.role,

            "content": message.content,

            "created_at": message.created_at

        }

        for message in history

    ]
