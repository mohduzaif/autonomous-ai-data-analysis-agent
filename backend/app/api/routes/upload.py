
from pathlib import Path
from uuid import uuid4
import shutil

from fastapi import APIRouter, File, HTTPException, UploadFile


# Initialize API router
router = APIRouter()


# Get project root directory
PROJECT_ROOT = Path(__file__).resolve().parents[4]

# Define upload directory
UPLOAD_DIR = PROJECT_ROOT / "data" / "uploads"

# Create upload directory if it does not exist
UPLOAD_DIR.mkdir(parents=True, exist_ok=True)


# Supported file extensions
ALLOWED_EXTENSIONS = {".csv", ".xlsx"}


@router.post("/", status_code=201)
def upload_dataset(file: UploadFile = File(...)):

    # Check whether filename exists
    if not file.filename:
        raise HTTPException(
            status_code=400,
            detail="No file was provided."
        )

    # Extract file extension
    file_extension = Path(file.filename).suffix.lower()

    # Check supported file format
    if file_extension not in ALLOWED_EXTENSIONS:
        raise HTTPException(
            status_code=400,
            detail="Only CSV and XLSX files are supported."
        )

    # Generate unique filename
    unique_filename = f"{uuid4().hex}{file_extension}"

    # Define destination path
    file_path = UPLOAD_DIR / unique_filename

    try:
        # Save uploaded file
        with file_path.open("wb") as buffer:
            shutil.copyfileobj(file.file, buffer)

    except OSError:
        raise HTTPException(
            status_code=500,
            detail="Failed to save the uploaded file."
        )

    # Return upload confirmation
    return {
        "message": "File uploaded successfully.",
        "original_filename": Path(file.filename).name,
        "stored_filename": unique_filename,
        "file_type": file_extension.lstrip("."),
        "storage_location": f"data/uploads/{unique_filename}"
    }
