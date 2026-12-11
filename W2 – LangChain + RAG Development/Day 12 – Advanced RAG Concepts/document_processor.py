from pathlib import Path

from langchain_community.document_loaders import (PyPDFLoader)

from langchain_text_splitters import (RecursiveCharacterTextSplitter)


# Load 
def load_pdf_documents(folder_path: str):

    documents = []

    folder = Path(folder_path)

    for pdf_file in folder.glob("*.pdf"):

        try:

            loader = PyPDFLoader(str(pdf_file))

            loaded_documents = loader.load()

            documents.extend(loaded_documents)

            print(f"Loaded: {pdf_file.name}")

        except Exception as error:

            print(f"Failed: {pdf_file.name}: {error}")

    return documents

# metadata 
def add_metadata(documents):

    for document in documents:

        source = document.metadata.get(
            "source", "unknown"
        )

        file_name = Path(source).name

        document.metadata["file_name"] = file_name

        document.metadata["category"] = "AI Learning"

    return documents

# split 
# def split_documents(documents):

#     splitter = RecursiveCharacterTextSplitter(

#         chunk_size=1000,

#         chunk_overlap=200,

#         add_start_index=True

#     )

#     chunks = splitter.split_documents(documents)

#     print(f"Total chunks: {len(chunks)}")

#     return chunks

# new spliter function 

from langchain_text_splitters import RecursiveCharacterTextSplitter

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

    chunks = splitter.split_documents(documents)

    print(f"Chunk size: {chunk_size}")
    print(f"Chunk overlap: {chunk_overlap}")
    print(f"Total chunks: {len(chunks)}")

    return chunks


def process_documents(folder_path: str):

    documents = load_pdf_documents(folder_path)

    if not documents:
        return []

    documents = add_metadata(documents)

    chunks = split_documents(documents)

    return chunks



# Document(
#     page_content="Python is widely used in AI...",
#     metadata={
#         "source": "documents/python_guide.pdf",
#         "page": 0,
#         "file_name": "python_guide.pdf",
#         "category": "AI Learning",
#         "start_index": 0
#     }
# )