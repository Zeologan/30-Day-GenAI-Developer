
from fastapi import FastAPI

from fastapi.middleware.cors import CORSMiddleware

from app.database import Base, engine

from app import models

from app.routes import (
    auth,
    documents,
    chat,
    admin
)


# Create database tables

Base.metadata.create_all(
    bind=engine
)


# Initialize FastAPI

app = FastAPI(
    title="Secure Multi-User RAG API",
    description="RAG application with JWT authentication and user isolation",
    version="1.0.0"
)


# CORS configuration for local frontend development

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",
        "http://localhost:5173"
    ],
    allow_credentials=True,
    allow_methods=["GET", "POST"],
    allow_headers=["Authorization", "Content-Type"]
)


# Register routers

app.include_router(auth.router)

app.include_router(documents.router)

app.include_router(chat.router)

app.include_router(admin.router)


# Health endpoint

@app.get("/health")
def health():

    return {
        "status": "healthy",
        "message": "Secure RAG API is running"
    }
