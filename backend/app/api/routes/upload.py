
from pathlib import Path
from uuid import uuid4
import shutil
from io import BytesIO

import pandas as pd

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

# Supported MIME types for each file extension to ensure that the uploaded file is of the correct type and not just based on its extension. This helps prevent malicious files from being uploaded.
ALLOWED_MIME_TYPES = {
    # CSV MIME types
    ".csv": {
        "text/csv",
        "application/csv",
        "application/vnd.ms-excel"
    },
    # XLSX MIME types
    ".xlsx": {
        "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
    }
}

# Set the file size limit to 10 MB
MAX_FILE_SIZE = 10 * 1024 * 1024

# Function to validate the MIME type of the uploaded file and raise an HTTPException if the MIME type is not supported for the given file extension
def validate_mime_type(file: UploadFile, extension: str):
    """
    Validate the MIME type of the uploaded file.
    """

    # Get the MIME type provided by the client
    mime_type = file.content_type

    # Check whether the MIME type is supported for this extension
    if mime_type not in ALLOWED_MIME_TYPES[extension]:
        raise HTTPException(
            status_code=400,
            detail=f"Invalid MIME type '{mime_type}' for {extension} file."
        )
    

# Function to validate the actual content of CSV and XLSX files and raise an HTTPException if the content is invalid or corrupted
def validate_file_content(file_content: bytes, extension: str):
    """
    Validate the actual content of CSV and XLSX files.
    """

    try:
        file_buffer = BytesIO(file_content)

        if extension == ".csv":
            df = pd.read_csv(file_buffer, encoding="utf-8-sig")

        elif extension == ".xlsx":
            df = pd.read_excel(file_buffer, engine="openpyxl")

        else:
            raise ValueError("Unsupported file format.")

        if df.empty:
            raise ValueError("The uploaded file contains no data.")

    except Exception as exc:
        raise HTTPException(
            status_code=400,
            detail=f"Invalid or corrupted {extension} file: {exc}"
        )



@router.post("/", status_code=201)
def upload_dataset(file: UploadFile = File(...)):

    # Check whether filename exists
    if not file.filename:
        raise HTTPException(
            status_code=400,
            detail="No file was provided."
        )

    # Extract file extension and validate the file type or extension.
    file_extension = Path(file.filename).suffix.lower()

    # Check supported file format
    if file_extension not in ALLOWED_EXTENSIONS:
        raise HTTPException(
            status_code=400,
            detail="Only CSV and XLSX files are supported."
        )

    # Validate uploaded file MIME type
    validate_mime_type(file, file_extension)

    # Read the file content into memory to check its size
    file_content = file.file.read(MAX_FILE_SIZE + 1)

    # Check if the file is empty
    if not file_content:
        raise HTTPException(
            status_code=400,
            detail="The uploaded file is empty."
        )

    # Check file size exceed the limit size or not
    if len(file_content) > MAX_FILE_SIZE:
        raise HTTPException(
            status_code=413,
            detail="File size exceeds the limit of 10 MB."
        )

    # validate the actual file content based on its extension
    validate_file_content(file_content, file_extension)

    # Generate unique filename
    unique_filename = f"{uuid4().hex}{file_extension}"

    # Define destination path
    file_path = UPLOAD_DIR / unique_filename

    try:
        # save the uploaded file to the destination path
        file_path.write_bytes(file_content)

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
