import os

from dotenv import load_dotenv
from openai import AsyncOpenAI
import asyncio


load_dotenv()

client = AsyncOpenAI(
    api_key=os.getenv("GROQ_API_KEY"),
    base_url="https://api.groq.com/openai/v1"
)


async def generate_response(
    prompt: str,
    temperature: float
):

    response = await client.chat.completions.create(

        model=os.getenv("GROQ_MODEL"),

        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],

        temperature=temperature,

        max_tokens=200

    )

    return response.choices[0].message.content


async def main():

    prompt = "Write a creative story about an AI robot."

    temperatures = [0.1, 0.7, 1.5]

    for temp in temperatures:

        print("\nTemperature:", temp)

        result = await generate_response(
            prompt,
            temp
        )

        print("Response:", result)


if __name__ == "__main__":

    asyncio.run(main())