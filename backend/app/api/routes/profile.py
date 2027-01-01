# This is a FastAPI router for the dataset profiling endpoint. It defines a single POST endpoint that accepts a file path as input and returns a message indicating that the endpoint is working.

# Import necessary modules from FastAPI
from pathlib import Path
import logging

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

from app.services.data_processor import load_dataset
from app.services.data_profiler import profile_dataset as generate_dataset_profile
from app.services.schema_detector import detect_dataset_schema

# Initialize the router
router = APIRouter()

# Set up logging for the module
logger = logging.getLogger(__name__)

# Define the directory where uploaded datasets are stored
PROJECT_ROOT = Path(__file__).resolve().parents[4]
UPLOAD_DIR = PROJECT_ROOT / "data" / "uploads"

# Define supported file extensions
ALLOWED_EXTENSIONS = {".csv", ".xlsx"}

# Define the request body structure
class ProfileRequest(BaseModel):
    file_name: str

# Define the POST endpoint for dataset profiling
@router.post("/")
def profile_dataset(request: ProfileRequest):

    # Get the file name from the request
    file_name = request.file_name

    # Check whether the filename is empty or not
    if not file_name.strip():
        raise HTTPException(
            status_code=400,
            detail="Filename cannot be empty."
        )

    # Prevent directory traversal and path components in the file name
    if Path(file_name).name != file_name or ".." in file_name:
        raise HTTPException(
            status_code=400,
            detail="Invalid file name. Directory traversal is not allowed."
        )

    # Check whether the file extension is supported or not
    file_extension = Path(file_name).suffix.lower()
    if file_extension not in ALLOWED_EXTENSIONS:
        raise HTTPException(
            status_code=400,
            detail="Only CSV and XLSX files are supported."
        )

    # Construct the full file path and check if the file exists
    file_path = UPLOAD_DIR / file_name

    if not file_path.is_file():
        raise HTTPException(
            status_code=404,
            detail="Dataset not found."
        )

    # Load the dataset using the load_dataset function
    try:
        df = load_dataset(str(file_path))

    # Handle exceptions raised during dataset loading and raise an HTTPException with appropriate status code and detail message
    except ValueError as exc:
        raise HTTPException(
            status_code=400,
            detail=f"Failed to load dataset: {exc}"
        )

    # Profile the dataset using the generate_dataset_profile function and handle any exceptions that may occur during profiling
    try:
        # Generate the dataset profile using the generate_dataset_profile function
        profile_result = generate_dataset_profile(df)

        # Extract dataset name from the uploaded filename
        dataset_name = Path(file_name).stem

        # Generate automatic schema metadata
        schema_result = detect_dataset_schema(df, dataset_name)

        # Add schema metadata to the existing profile
        profile_result["schema"] = schema_result

    except Exception:
        logger.exception("Dataset profiling failed.")

        raise HTTPException(
            status_code=500,
            detail="An unexpected error occurred while profiling the dataset."
        )


    # Return a success message along with the dataset's profile
    return {
        "message": "Dataset profiled successfully.",
        "filename": file_name,
        "profile": profile_result,
    }