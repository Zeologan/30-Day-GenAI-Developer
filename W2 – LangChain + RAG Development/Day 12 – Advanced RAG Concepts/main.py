# from embedding_service import get_embedding_model

# def test_embeddings():

#     embeddings = get_embedding_model()

#     text = "Python is used in AI development."

#     vector = embeddings.embed_query(text)

#     print("Embedding:", vector)

#     print("Dimensions:", len(vector))

# if __name__ == "__main__":

#     test_embeddings()

from document_processor import process_documents

from vector_store import (
    create_vector_store,
    load_vector_store,
    search_documents,
    search_by_category,
    display_results
)

def main():

    documents_path = "./documents"

    # Step 1: Process documents

    chunks = process_documents(documents_path)

    if not chunks:

        print("No document chunks found.")

        return

    # Step 2: Generate embeddings
    # Step 3: Store embeddings in ChromaDB

    vector_store = create_vector_store(chunks)

    # Step 4: Ask user query

    query = input(
        "\nEnter your question: "
    ).strip()

    if not query:

        print("Please enter a valid question.")

        return

    # Step 5: Perform similarity search

    results = search_documents(

        vector_store,

        query,

        k=3

    )

    # Step 6: Display results

    print("\nRetrieved Documents:")

    display_results(results)

if __name__ == "__main__":

    main()