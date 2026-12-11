from langchain_chroma import Chroma

from embedding_service import get_embedding_model

def create_vector_store(chunks):

    embeddings = get_embedding_model()

    vector_store = Chroma.from_documents(

        documents=chunks,

        embedding=embeddings,

        collection_name="ai_learning_documents",

        persist_directory="./chroma_db"

    )

    print("Documents stored in ChromaDB.")

    return vector_store


def load_vector_store():

    embeddings = get_embedding_model()

    vector_store = Chroma(

        collection_name="ai_learning_documents",

        embedding_function=embeddings,

        persist_directory="./chroma_db"

    )

    return vector_store

def search_documents(
    vector_store,
    query: str,
    k: int = 3
):

    results = vector_store.similarity_search(

        query=query,

        k=k

    )

    return results

# Metadata Filtering 
def search_by_category(
    vector_store,
    query: str,
    category: str,
    k: int = 3
):

    results = vector_store.similarity_search(

        query=query,

        k=k,

        filter={
            "category": category
        }

    )

    return results

def display_results(results):

    for index, document in enumerate(results):

        print(f"\nResult: {index + 1}")

        print("Content:")

        print(document.page_content)

        print("\nSource:")

        print(document.metadata.get("source"))

        print("Page:")

        print(document.metadata.get("page"))

        print("-" * 50)