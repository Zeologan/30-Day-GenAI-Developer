
from pathlib import Path

from document_processor import (
    load_pdf_documents,
    add_metadata,
    split_documents
)

from embedding_service import get_embedding_model
from langchain_chroma import Chroma

def create_experiment_store(
    documents,
    chunk_size: int,
    chunk_overlap: int
):

    chunks = split_documents(
        documents,
        chunk_size=chunk_size,
        chunk_overlap=chunk_overlap
    )

    if not chunks:
        print("No chunks generated.")
        return None

    embeddings = get_embedding_model()

    persist_directory = (
        f"./chroma_experiments/chunk_{chunk_size}"
    )

    vector_store = Chroma.from_documents(
        documents=chunks,
        embedding=embeddings,
        collection_name=f"chunk_{chunk_size}",
        persist_directory=persist_directory
    )

    print(
        f"Created vector database for "
        f"chunk size {chunk_size}"
    )

    return vector_store

def main():

    documents = load_pdf_documents("./documents")

    if not documents:
        print("No PDF documents found.")
        return

    documents = add_metadata(documents)

    configurations = [
        (500, 100),
        (1000, 200),
        (1500, 300)
    ]

    for chunk_size, overlap in configurations:

        create_experiment_store(
            documents=documents,
            chunk_size=chunk_size,
            chunk_overlap=overlap
        )

if __name__ == "__main__":
    main()