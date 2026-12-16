
import os

from langchain_community.document_loaders import (
    PyPDFLoader
)

from langchain_text_splitters import (
    RecursiveCharacterTextSplitter
)

from langchain_community.vectorstores import Chroma

from app.config import (
    embeddings,
    CHROMA_PATH,
    COLLECTION_NAME
)


DOCUMENTS_PATH = "./documents"


def load_documents():

    documents = []

    if not os.path.exists(DOCUMENTS_PATH):
        raise FileNotFoundError(
            "documents folder does not exist"
        )

    pdf_files = [
        file for file in os.listdir(DOCUMENTS_PATH)
        if file.lower().endswith(".pdf")
    ]

    if not pdf_files:
        raise ValueError(
            "No PDF files found in documents folder"
        )

    for filename in pdf_files:

        file_path = os.path.join(
            DOCUMENTS_PATH,
            filename
        )

        print(f"Loading: {filename}")

        loader = PyPDFLoader(file_path)

        pages = loader.load()

        documents.extend(pages)

    print(f"Total pages loaded: {len(documents)}")

    return documents


def split_documents(documents):

    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=800,
        chunk_overlap=150,
        length_function=len
    )

    chunks = text_splitter.split_documents(
        documents
    )

    print(f"Total chunks created: {len(chunks)}")

    return chunks


def create_vector_database(chunks):

    os.makedirs(CHROMA_PATH, exist_ok=True)

    # Remove the previous collection so that
    # rerunning ingestion doesn't duplicate chunks.
    client_store = Chroma(
        persist_directory=CHROMA_PATH,
        embedding_function=embeddings,
        collection_name=COLLECTION_NAME
    )

    client_store.delete_collection()

    vectorstore = Chroma.from_documents(
        documents=chunks,
        embedding=embeddings,
        persist_directory=CHROMA_PATH,
        collection_name=COLLECTION_NAME
    )

    print("ChromaDB created successfully!")

    return vectorstore


def ingest_documents():

    documents = load_documents()

    chunks = split_documents(documents)

    vectorstore = create_vector_database(
        chunks
    )

    print("\nDocument ingestion completed!")

    return vectorstore


if __name__ == "__main__":

    ingest_documents()
