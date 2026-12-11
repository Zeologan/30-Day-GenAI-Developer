
from vector_store import load_vector_store
from llm_service import generate_response


def retrieve_context(vector_store, query: str, k: int = 3):
    """
    Retrieve relevant document chunks from ChromaDB.
    """

    results = vector_store.similarity_search(
        query=query,
        k=k
    )

    return results


def format_context(documents):
    """
    Convert retrieved document chunks into context text.
    """

    context_parts = []

    for index, document in enumerate(documents, start=1):

        source = document.metadata.get(
            "file_name",
            document.metadata.get("source", "Unknown")
        )

        page = document.metadata.get("page", "Unknown")

        context_parts.append(
            f"""
            Source {index}: {source}
            Page: {page}

            Content:
            {document.page_content}
            """
        )

    return "\n\n".join(context_parts)


def create_rag_prompt(query: str, context: str):
    """
    Inject retrieved context into the LLM prompt.
    """

    prompt = f"""
    You are a PDF question-answering assistant.

    Answer the question using only the information
    provided in the context.

    Instructions:
    1. Do not make up information.
    2. If the answer is not available in the context,
       say that it was not found in the documents.
    3. Give a clear and simple explanation.
    4. Mention the source when possible.

    Context:
    {context}

    User Question:
    {query}

    Answer:
    """

    return prompt


def ask_question(query: str, k: int = 3):
    """
    Complete RAG pipeline:
    Retrieve -> Context -> Prompt -> Generate
    """

    vector_store = load_vector_store()

    documents = retrieve_context(
        vector_store=vector_store,
        query=query,
        k=k
    )

    if not documents:
        return {
            "answer": "No relevant information was found.",
            "sources": []
        }

    context = format_context(documents)

    # prompt = create_rag_prompt(
    #     query=query,
    #     context=context
    # )

    compressed_context = compress_context(
    query=query,
    context=context
)

    answer = generate_response(compressed_context)

    sources = []

    for document in documents:
        source = document.metadata.get(
            "file_name",
            document.metadata.get("source", "Unknown")
        )

        page = document.metadata.get("page", "Unknown")

        sources.append({
            "file": source,
            "page": page
        })

    return {
        "answer": answer,
        "sources": sources
    }


def compress_context(query: str, context: str):

    prompt = f"""
    You are a context extraction assistant.

    Extract only the exact information relevant
    to answering the user's question.

    Rules:
    1. Use only information from the context.
    2. Do not add new facts.
    3. Preserve important technical details.
    4. If no relevant information exists,
       return: No relevant context found.

    User question:
    {query}

    Retrieved context:
    {context}

    Relevant extracted information:
    """

    return generate_response(prompt)