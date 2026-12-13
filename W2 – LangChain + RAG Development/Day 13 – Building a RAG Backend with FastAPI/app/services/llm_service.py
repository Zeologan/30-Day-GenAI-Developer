
from openai import OpenAI

from app.config import GROQ_API_KEY, GROQ_MODEL

if not GROQ_API_KEY:
    raise ValueError("GROQ_API_KEY is missing")

client = OpenAI(
    api_key=GROQ_API_KEY,
    base_url="https://api.groq.com/openai/v1"
)

def generate_answer(
    question: str,
    context: str
):

    prompt = f"""
    Answer the user's question using only
    the provided document context.

    Instructions:
    1. Do not invent information.
    2. If the answer is not available,
       say it was not found in the documents.
    3. Provide a clear explanation.
    4. Use the context as your source.

    Document Context:
    {context}

    User Question:
    {question}

    Answer:
    """

    response = client.chat.completions.create(
        model=GROQ_MODEL,
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.2
    )

    return response.choices[0].message.content