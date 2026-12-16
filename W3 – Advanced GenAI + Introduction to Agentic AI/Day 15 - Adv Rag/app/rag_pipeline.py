
from langchain_core.prompts import ChatPromptTemplate

from app.config import llm

from app.vector_store import retrieve_documents


def generate_answer(question, documents):

    context = "\n\n".join(
        document.page_content
        for document in documents
    )

    prompt = ChatPromptTemplate.from_messages([
        (
            "system",
            """
            You are a document-based AI assistant.

            Answer questions using only the
            provided document context.

            If the answer is not available
            in the context, say:

            I don't know based on the documents.

            Never invent information.
            """
        ),
        (
            "human",
            """
            Context:
            {context}

            Question:
            {question}

            Answer:
            """
        )
    ])

    chain = prompt | llm

    response = chain.invoke({
        "context": context,
        "question": question
    })

    return response.content


def ask_question(question, k=5):

    documents = retrieve_documents(
        question,
        k=k
    )

    if not documents:
        return {
            "answer": "No relevant documents found.",
            "sources": []
        }

    answer = generate_answer(
        question,
        documents
    )

    sources = list(set(
        document.metadata.get("source", "unknown")
        for document in documents
    ))

    return {
        "answer": answer,
        "sources": sources
    }
