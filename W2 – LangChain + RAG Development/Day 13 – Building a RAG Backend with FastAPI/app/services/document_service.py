
from pathlib import Path
from uuid import uuid4

from fastapi import UploadFile, HTTPException

from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter

from app.config import UPLOAD_DIR, MAX_FILE_SIZE
from app.services.vector_service import store_document_chunks

async def upload_and_process_document(
    file: UploadFile,
    username: str
):

    if not file.filename:
        raise HTTPException(
            status_code=400,
            detail="Filename is required"
        )

    if Path(file.filename).suffix.lower() != ".pdf":
        raise HTTPException(
            status_code=400,
            detail="Only PDF files are allowed"
        )

    document_id = str(uuid4())

    user_directory = UPLOAD_DIR / username

    user_directory.mkdir(
        parents=True,
        exist_ok=True
    )

    file_path = user_directory / f"{document_id}.pdf"

    total_size = 0

    try:

        # Save in chunks to avoid loading
        # the entire upload into memory.

        with file_path.open("wb") as output_file:

            while True:

                content = await file.read(1024 * 1024)

                if not content:
                    break

                total_size += len(content)

                if total_size > MAX_FILE_SIZE:

                    raise HTTPException(
                        status_code=413,
                        detail="PDF exceeds the 10 MB limit"
                    )

                output_file.write(content)

        # Basic PDF signature check
        with file_path.open("rb") as input_file:

            signature = input_file.read(5)

        if signature != b"%PDF-":

            raise HTTPException(
                status_code=400,
                detail="Invalid PDF file"
            )

        # Extract PDF text
        loader = PyPDFLoader(str(file_path))

        documents = loader.load()

        if not documents:

            raise HTTPException(
                status_code=400,
                detail="No readable content found in PDF"
            )

        # Add document metadata
        for document in documents:

            document.metadata["file_name"] = file.filename

        # Split PDF into chunks
        splitter = RecursiveCharacterTextSplitter(
            chunk_size=1000,
            chunk_overlap=200,
            add_start_index=True
        )

        chunks = splitter.split_documents(documents)

        if not chunks:

            raise HTTPException(
                status_code=400,
                detail="Could not generate document chunks"
            )

        # Store embeddings in ChromaDB
        store_document_chunks(
            chunks=chunks,
            document_id=document_id,
            username=username
        )

        return {
            "document_id": document_id,
            "file_name": file.filename,
            "total_chunks": len(chunks)
        }

    except HTTPException:
        file_path.unlink(missing_ok=True)
        raise

    except Exception as error:
        file_path.unlink(missing_ok=True)

        raise HTTPException(
            status_code=500,
            detail=f"Document processing failed: {str(error)}"
        )

    finally:
        await file.close()