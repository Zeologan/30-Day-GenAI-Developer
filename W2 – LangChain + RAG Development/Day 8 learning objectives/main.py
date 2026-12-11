import os
from dotenv import load_dotenv
from pydantic import BaseModel, Field
# from langchain_openai import ChatOpenAI
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import (PydanticOutputParser)


load_dotenv()

api_key = os.getenv("GROQ_API_KEY")
base_url = os.getenv("GROQ_BASE_URL")
model_name = os.getenv("GROQ_MODEL")

if not api_key:
    raise ValueError("GROQ_API_KEY is missing")

# chat model
def get_chat_model():

    model = ChatGroq(
        model=model_name,
        api_key=api_key,
        base_url=base_url,
        temperature=0.3,
        max_retries=2
    )

    return model

# Pydantic schema
class CourseDetails(BaseModel):

    topic: str = Field(
        description="Course topic"
    )

    difficulty: str = Field(
        description="Course difficulty level"
    )

    duration: str = Field(
        description="Course duration"
    )

    description: str = Field(
        description="Course description"
    )

# output parser 
def get_output_parser():

    parser = PydanticOutputParser(
        pydantic_object=CourseDetails
    )

    return parser

# prompt template 
def get_prompt_template(parser):

    prompt = ChatPromptTemplate.from_messages([

        (
            "system",
            """
            You are an expert course curriculum designer.

            Generate course details based on the user's topic.

            Follow these formatting instructions:

            {format_instructions}
            """
        ),

        (
            "human",
            "Create a course for: {topic}"
        )

    ])

    return prompt.partial(
        format_instructions=parser.get_format_instructions()
    )


# LCEL chain 
def create_course_chain():

    model = get_chat_model()

    parser = get_output_parser()

    prompt = get_prompt_template(parser)

    chain = prompt | model | parser

    return chain

# execution function
def generate_course(topic: str):

    chain = create_course_chain()

    result = chain.invoke({
        "topic": topic
    })

    return result


# Main function 
def main():

    topic = input(
        "Enter course topic: "
    ).strip()

    if not topic:
        print("Please enter a valid topic.")
        return

    try:

        result = generate_course(topic)

        print("\nGenerated Course Details")

        print("Topic:", result.topic)

        print("Difficulty:", result.difficulty)

        print("Duration:", result.duration)

        print("Description:", result.description)

    except Exception as error:

        print("Error:", error)

if __name__ == "__main__":
    main()