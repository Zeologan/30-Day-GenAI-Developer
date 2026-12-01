import os
import httpx

from dotenv import load_dotenv

load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")

GROQ_API_URL = "https://api.groq.com/openai/v1/chat/completions"


async def generate_ai_response(
    prompt: str,
    model: str
) -> str:

    if not GROQ_API_KEY:
        raise ValueError("Groq API key is missing")

    headers = {
        "Authorization": f"Bearer {GROQ_API_KEY}",
        "Content-Type": "application/json"
    }

    payload = {
        "model": model,
        "messages": [
            {
                "role": "user",
                "content": prompt
            }
        ],
        "temperature": 0.7
    }

    async with httpx.AsyncClient(
        timeout=30.0
    ) as client:

        response = await client.post(
            GROQ_API_URL,
            headers=headers,
            json=payload
        )

        response.raise_for_status()

        result = response.json()

        return result["choices"][0]["message"]["content"]