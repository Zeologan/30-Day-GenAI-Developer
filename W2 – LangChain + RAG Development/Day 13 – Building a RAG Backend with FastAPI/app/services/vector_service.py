
from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings

from app.config import CHROMA_DIR

COLLECTION_NAME = "rag_documents"

def get_embedding_model():

    return HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2",
        model_kwargs={"device": "cpu"},
        encode_kwargs={"normalize_embeddings": True}
    )

def get_vector_store():

    embeddings = get_embedding_model()

    vector_store = Chroma(
        collection_name=COLLECTION_NAME,
        embedding_function=embeddings,
        persist_directory=str(CHROMA_DIR)
    )

    return vector_store

def store_document_chunks(
    chunks,
    document_id: str,
    username: str
):

    vector_store = get_vector_store()

    ids = []

    for index, chunk in enumerate(chunks):

        chunk.metadata["document_id"] = document_id

        chunk.metadata["user_id"] = username

        chunk.metadata["chunk_index"] = index

        ids.append(
            f"{document_id}_{index}"
        )

    vector_store.add_documents(
        documents=chunks,
        ids=ids
    )

    return vector_store

def search_documents(
    query: str,
    username: str,
    k: int = 3
):

    vector_store = get_vector_store()

    results = vector_store.similarity_search(
        query=query,
        k=k,
        filter={
            "user_id": username
        }
    )

    return results