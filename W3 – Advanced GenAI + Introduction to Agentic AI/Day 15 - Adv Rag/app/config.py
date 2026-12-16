
import os

from dotenv import load_dotenv

from langchain_openai import ChatOpenAI

from langchain_community.embeddings import (
    HuggingFaceEmbeddings
)


load_dotenv()


# Environment variables

GROQ_API_KEY = os.getenv("GROQ_API_KEY")

GROQ_MODEL = os.getenv(
    "GROQ_MODEL",
    "openai/gpt-oss-20b"
)

EMBEDDING_MODEL = os.getenv(
    "EMBEDDING_MODEL",
    "sentence-transformers/all-MiniLM-L6-v2"
)

CHROMA_PATH = os.getenv(
    "CHROMA_PATH",
    "./chroma_db"
)

COLLECTION_NAME = os.getenv(
    "COLLECTION_NAME",
    "rag_evaluation"
)


# Validate API key

if not GROQ_API_KEY:
    raise ValueError(
        "GROQ_API_KEY is missing from .env"
    )


# Initialize LLM

llm = ChatOpenAI(
    model=GROQ_MODEL,
    api_key=GROQ_API_KEY,
    base_url="https://api.groq.com/openai/v1",
    temperature=0
)


# Initialize embedding model

embeddings = HuggingFaceEmbeddings(
    model_name=EMBEDDING_MODEL
)
