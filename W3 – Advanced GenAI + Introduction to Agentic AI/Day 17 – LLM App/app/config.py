
import os

from dotenv import load_dotenv

from langchain_openai import ChatOpenAI

from langchain_community.embeddings import (
    HuggingFaceEmbeddings
)

load_dotenv()


# Groq configuration

GROQ_API_KEY = os.getenv("GROQ_API_KEY")

GROQ_MODEL = os.getenv(
    "GROQ_MODEL",
    "openai/gpt-oss-20b"
)


# JWT configuration

JWT_SECRET_KEY = os.getenv("JWT_SECRET_KEY")

JWT_ALGORITHM = os.getenv(
    "JWT_ALGORITHM",
    "HS256"
)

ACCESS_TOKEN_EXPIRE_MINUTES = int(
    os.getenv(
        "ACCESS_TOKEN_EXPIRE_MINUTES",
        "30"
    )
)


# Database configuration

DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "sqlite:///./secure_rag.db"
)


# ChromaDB configuration

CHROMA_PATH = os.getenv(
    "CHROMA_PATH",
    "./chroma_db"
)


EMBEDDING_MODEL = os.getenv(
    "EMBEDDING_MODEL",
    "sentence-transformers/all-MiniLM-L6-v2"
)


if not GROQ_API_KEY:
    raise ValueError("Missing GROQ_API_KEY")

if not JWT_SECRET_KEY:
    raise ValueError("Missing JWT_SECRET_KEY")


# LLM

llm = ChatOpenAI(
    model=GROQ_MODEL,
    api_key=GROQ_API_KEY,
    base_url="https://api.groq.com/openai/v1",
    temperature=0
)


# Embeddings

embeddings = HuggingFaceEmbeddings(
    model_name=EMBEDDING_MODEL
)
