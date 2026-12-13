from functools import lru_cache

from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma

from app.config import CHROMA_DIR


@lru_cache(maxsize=1)
def get_embedding_model():

    return HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2",
        model_kwargs={"device": "cpu"},
        encode_kwargs={"normalize_embeddings": True}
    )


def get_vector_store():

    return Chroma(
        collection_name="document_intelligence",
        embedding_function=get_embedding_model(),
        persist_directory=str(CHROMA_DIR)
    )


def store_document_chunks(
    chunks,
    document_id,
    username
):

    vector_store = get_vector_store()

    ids = []

    for index, chunk in enumerate(chunks):

        chunk.metadata["document_id"] = document_id
        chunk.metadata["user_id"] = username
        chunk.metadata["chunk_index"] = index

        ids.append(f"{document_id}_{index}")

    vector_store.add_documents(
        documents=chunks,
        ids=ids
    )

    return len(chunks)


def search_documents(
    query,
    username,
    k=5
):

    vector_store = get_vector_store()

    documents = vector_store.similarity_search(
        query=query,
        k=k,
        filter={
            "user_id": username
        }
    )

    return documents