from app.services.vector_service import search_documents
from app.services.llm_service import generate_answer


def ask_question(
    question,
    username,
    conversation_history=None
):

    documents = search_documents(
        query=question,
        username=username,
        k=5
    )

    if not documents:
        return {
            "answer": "I couldn't find relevant information in your uploaded documents.",
            "sources": []
        }

    context_parts = []
    sources = []

    for index, document in enumerate(documents, start=1):

        metadata = document.metadata

        file_name = metadata.get(
            "file_name",
            "Unknown document"
        )

        # PyPDFLoader commonly stores page numbers as zero-based.
        page_number = metadata.get("page")

        if page_number is not None:
            page_number = int(page_number) + 1

        source_label = f"Source {index}"

        context_parts.append(
            f"""
            [{source_label}]
            File: {file_name}
            Page: {page_number}

            Content:
            {document.page_content}
            """
        )

        sources.append({
            "source": source_label,
            "document_id": metadata.get("document_id"),
            "file_name": file_name,
            "page": page_number
        })

    context = "\n\n".join(context_parts)

    answer = generate_answer(
        question=question,
        context=context,
        conversation_history=conversation_history or []
    )

    return {
        "answer": answer,
        "sources": sources
    }