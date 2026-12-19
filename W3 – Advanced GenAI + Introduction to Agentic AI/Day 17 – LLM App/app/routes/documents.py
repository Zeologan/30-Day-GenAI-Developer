
import uuid

from pathlib import Path

from fastapi import (
    APIRouter,
    Depends,
    UploadFile,
    File,
    HTTPException
)

from app.models import User

from app.dependencies import get_current_user

from app.rag_service import store_user_document

from app.optimization import clear_user_cache

router = APIRouter(
    prefix="/documents",
    tags=["Documents"]
)


STORAGE_PATH = Path("./storage")

MAX_FILE_SIZE = 10 * 1024 * 1024


@router.post("/upload")
async def upload_document(

    file: UploadFile = File(...),

    current_user: User = Depends(
        get_current_user
    )

):

    # Validate filename and extension

    if not file.filename:

        raise HTTPException(
            status_code=400,
            detail="Filename is required"
        )

    original_filename = Path(
        file.filename
    ).name

    if Path(original_filename).suffix.lower() != ".pdf":

        raise HTTPException(
            status_code=400,
            detail="Only PDF files are allowed"
        )

    # Read uploaded file

    content = await file.read(
        MAX_FILE_SIZE + 1
    )

    if len(content) > MAX_FILE_SIZE:

        raise HTTPException(
            status_code=413,
            detail="Maximum upload size is 10 MB"
        )

    # Basic PDF signature validation

    if not content.startswith(b"%PDF-"):

        raise HTTPException(
            status_code=400,
            detail="Invalid PDF file"
        )

    # Create user-specific storage directory

    user_directory = (
        STORAGE_PATH / f"user_{current_user.id}"
    )

    user_directory.mkdir(
        parents=True,
        exist_ok=True
    )

    # Generate server-side filename

    generated_filename = (
        f"{uuid.uuid4().hex}.pdf"
    )

    file_path = (
        user_directory / generated_filename
    )

    try:

        # Save uploaded file

        file_path.write_bytes(content)

        # Process and store in user's collection

        total_chunks = store_user_document(
            user_id=current_user.id,
            file_path=str(file_path),
            original_filename=original_filename
        )

        # Invalidate previous answers for this user.
        clear_user_cache(current_user.id)

        return {

            "message": "Document uploaded successfully",

            "filename": original_filename,

            "total_chunks": total_chunks

        }

    except Exception:

        file_path.unlink(missing_ok=True)

        raise HTTPException(
            status_code=500,
            detail="Document processing failed"
        )
