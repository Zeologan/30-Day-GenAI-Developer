# Import libraries
from pathlib import Path

from langchain_community.document_loaders import (
    PyPDFLoader,
    TextLoader
)

from langchain_text_splitters import (RecursiveCharacterTextSplitter)


# reads all PDF files function
def load_pdf_documents(folder_path: str):

    
    documents = []

    folder = Path(folder_path)

    pdf_files = list(folder.glob("*.pdf"))

    for pdf_file in pdf_files:

        try:

            loader = PyPDFLoader(str(pdf_file))

            loaded_documents = loader.load()

            documents.extend(loaded_documents)

            print(
                f"Loaded: {pdf_file.name}"
            )

        except Exception as error:

            print(
                f"Failed: {pdf_file.name} - {error}"
            )

    return documents 

# Load TXT documents 
def load_text_documents(folder_path: str):

    documents = []

    folder = Path(folder_path)

    text_files = list(folder.glob("*.txt"))

    for text_file in text_files:

        try:

            loader = TextLoader(
                str(text_file),
                encoding="utf-8"
            )

            loaded_documents = loader.load()

            documents.extend(loaded_documents)

            print(
                f"Loaded: {text_file.name}"
            )

        except Exception as error:

            print(
                f"Failed: {text_file.name} - {error}"
            )

    return documents    


# loads both PDF and TXT files. 
def load_all_documents(folder_path: str):

    pdf_documents = load_pdf_documents(
        folder_path
    )

    text_documents = load_text_documents(
        folder_path
    )

    all_documents = (
        pdf_documents + text_documents
    )

    print(
        f"Total pages/documents loaded: {len(all_documents)}"
    )

    return all_documents

# Add custom metadata 
def add_custom_metadata(documents):

    for document in documents:

        source = document.metadata.get(
            "source", "unknown"
        )

        file_name = Path(source).name

        document.metadata["file_name"] = file_name

        document.metadata["file_type"] = (
            Path(source).suffix.lower()
        )

        document.metadata["category"] = "AI Learning"

    return documents


# create our chunking function. 
def split_documents(
    documents,
    chunk_size: int = 1000,
    chunk_overlap: int = 200
):

    splitter = RecursiveCharacterTextSplitter(

        chunk_size=chunk_size,

        chunk_overlap=chunk_overlap,

        add_start_index=True

    )

    chunks = splitter.split_documents(
        documents
    )

    print(
        f"Total chunks generated: {len(chunks)}"
    )

    return chunks

# Generated chunks 
def inspect_chunks(chunks):

    
    for index, chunk in enumerate(chunks):

        print(f"\nChunk Number: {index + 1}")

        print("Content:")

        print(chunk.page_content)

        print("\nMetadata:")

        print(chunk.metadata)

        print("-" * 50)