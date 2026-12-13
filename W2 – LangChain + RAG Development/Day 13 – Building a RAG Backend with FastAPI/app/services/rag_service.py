
from app.services.vector_service import search_documents
from app.services.llm_service import generate_answer

def ask_question(
    question: str,
    username: str
):

    # Step 1: Retrieve relevant chunks
    documents = search_documents(
        query=question,
        username=username,
        k=3
    )

    if not documents:

        return {
            "answer": "No relevant documents were found.",
            "sources": []
        }

    # Step 2: Prepare context
    context_parts = []

    sources = []

    for document in documents:

        context_parts.append(
            document.page_content
        )

        sources.append({
            "file_name": document.metadata.get(
                "file_name",
                "Unknown"
            ),
            "page": document.metadata.get(
                "page",
                "Unknown"
            ),
            "document_id": document.metadata.get(
                "document_id",
                "Unknown"
            )
        })

    context = "\n\n".join(context_parts)

    # Step 3: Generate answer
    answer = generate_answer(
        question=question,
        context=context
    )

    return {
        "answer": answer,
        "sources": sources
    }