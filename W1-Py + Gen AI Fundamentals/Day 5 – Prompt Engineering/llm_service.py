import os
import json

from openai import OpenAI
from dotenv import load_dotenv

from schemas import ResumeAnalysis

load_dotenv()

def create_llm_client():

    api_key = os.getenv("GROQ_API_KEY")

    if not api_key:
        raise ValueError("GROQ_API_KEY is missing")

    return OpenAI(
        api_key=api_key,
        base_url="https://api.groq.com/openai/v1"
    )

def generate_text(prompt: str) -> str:

    client = create_llm_client()

    model = os.getenv("GROQ_MODEL")

    response = client.chat.completions.create(
        model=model,
        messages=[
            {
                "role": "system",
                "content": (
                    "You are a professional AI assistant. "
                    "Follow the user's instructions carefully. "
                    "Never invent facts."
                )
            },
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.3
    )

    content = response.choices[0].message.content

    if not content:
        raise ValueError("The LLM returned an empty response")

    return content

def generate_json(prompt: str) -> ResumeAnalysis:

    client = create_llm_client()

    model = os.getenv("GROQ_MODEL")

    response = client.chat.completions.create(
        model=model,
        messages=[
            {
                "role": "system",
                "content": (
                    "You are a data extraction assistant. "
                    "Return valid JSON only. "
                    "Never invent missing information."
                )
            },
            {
                "role": "user",
                "content": prompt
            }
        ],
        response_format={
            "type": "json_object"
        },
        temperature=0
    )

    content = response.choices[0].message.content

    if not content:
        raise ValueError("The LLM returned an empty JSON response")

    # Parse JSON text into a Python dictionary
    data = json.loads(content)

    # Validate the dictionary using Pydantic
    result = ResumeAnalysis.model_validate(data)

    return result