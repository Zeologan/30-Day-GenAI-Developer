import os

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(
    api_key=os.getenv("GROQ_API_KEY"),
    base_url="https://api.groq.com/openai/v1"
)

MODEL = os.getenv(
    "GROQ_MODEL",
    "openai/gpt-oss-20b"
)


def generate_answer(
    question,
    context,
    conversation_history=None
):

    messages = [
        {
            "role": "system",
            "content": """
            You are a document question-answering assistant.

            Answer using the supplied document context.
            Do not invent facts that are not supported by the context.
            If the context does not contain the answer, say so.

            Cite supporting passages using labels such as [Source 1].
            Conversation history helps understand follow-up questions,
            but it is not evidence for factual claims.
            """
        }
    ]

    # Include only the most recent six messages.
    for message in (conversation_history or [])[-6:]:

        role = message["role"]

        if role in ("user", "assistant"):
            messages.append({
                "role": role,
                "content": message["content"]
            })

    messages.append({
        "role": "user",
        "content": f"""
        Question:
        {question}

        Retrieved document context:
        {context}

        Answer the question using the retrieved context.
        Include source labels where relevant.
        """
    })

    response = client.chat.completions.create(
        model=MODEL,
        messages=messages,
        temperature=0.2
    )

    return response.choices[0].message.content