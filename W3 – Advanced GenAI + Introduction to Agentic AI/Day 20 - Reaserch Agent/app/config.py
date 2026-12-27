import os

from dotenv import load_dotenv
from langchain_openai import ChatOpenAI

load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")
GROQ_MODEL = os.getenv(
    "GROQ_MODEL",
    "openai/gpt-oss-20b"
)

TAVILY_API_KEY = os.getenv("TAVILY_API_KEY")


def get_llm():

    if not GROQ_API_KEY:
        raise ValueError("GROQ_API_KEY is missing")

    llm = ChatOpenAI(
        model=GROQ_MODEL,
        api_key=GROQ_API_KEY,
        base_url="https://api.groq.com/openai/v1",
        temperature=0
    )

    return llm