import os
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()

BASE_DIR = Path(__file__).resolve().parent.parent

STORAGE_DIR = BASE_DIR / "storage"

UPLOAD_DIR = STORAGE_DIR / "uploads"

CHROMA_DIR = STORAGE_DIR / "chroma_db"

DATABASE_PATH = STORAGE_DIR / "chat_history.db"

MAX_FILE_SIZE = 10 * 1024 * 1024  # 10 MB

GROQ_API_KEY = os.getenv("GROQ_API_KEY")

GROQ_MODEL = os.getenv(
    "GROQ_MODEL",
    "openai/gpt-oss-20b"
)

AUTH_USERNAME = os.getenv("AUTH_USERNAME")
AUTH_PASSWORD = os.getenv("AUTH_PASSWORD")

def create_storage_directories():

    UPLOAD_DIR.mkdir(
        parents=True,
        exist_ok=True
    )

    CHROMA_DIR.mkdir(
        parents=True,
        exist_ok=True
    )