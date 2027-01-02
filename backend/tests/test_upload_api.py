
# Import necessary modules and Libraries
from fastapi.testclient import TestClient

import pytest
from io import BytesIO
import pandas as pd

from app.main import app
from app.api.routes import upload as upload_route


# Initialize the test client function to simulate HTTP requests to the FastAPI application. This allows for testing the API endpoints without running a live server.
client = TestClient(app)

def test_upload_csv_with_valid_mime_type(tmp_path, monkeypatch):
    """
    Test uploading a CSV file with a valid MIME type.
    """

    # Override the upload directory for testing
    monkeypatch.setattr(upload_route, "UPLOAD_DIR", tmp_path)

    # Create sample CSV content
    csv_content = b"name,age\nAli,25\nSara,30"

    # Send a POST request with the CSV file
    response = client.post(
        "/api/v1/upload/",
        files={
            "file": ("sample.csv", csv_content, "text/csv")
        }
    )

    # Verify the response status code
    assert response.status_code == 201

    # Extract the response data
    response_data = response.json()

    # Verify the response information
    assert response_data["message"] == "File uploaded successfully."
    assert response_data["original_filename"] == "sample.csv"
    assert response_data["file_type"] == "csv"

    # Verify that the uploaded file was saved
    stored_file = tmp_path / response_data["stored_filename"]

    assert stored_file.exists()
    assert stored_file.read_bytes() == csv_content


# Test function for uploading XLSX files with valid MIME type 
@pytest.mark.parametrize(
    "mime_type",
    [
        "application/csv",
        "application/vnd.ms-excel"
    ]
)
def test_upload_csv_with_alternative_mime_types(
    tmp_path, monkeypatch, mime_type
):
    """
    Test uploading CSV files with alternative valid MIME types.
    """

    # Override the upload directory for testing
    monkeypatch.setattr(upload_route, "UPLOAD_DIR", tmp_path)

    # Create sample CSV content
    csv_content = b"name,age\nAli,25\nSara,30"

    # Send a POST request with the specified MIME type
    response = client.post(
        "/api/v1/upload/",
        files={
            "file": ("sample.csv", csv_content, mime_type)
        }
    )

    # Verify the response status code
    assert response.status_code == 201

    # Extract response data
    response_data = response.json()

    # Verify the uploaded file was saved correctly
    stored_file = tmp_path / response_data["stored_filename"]

    assert stored_file.exists()
    assert stored_file.read_bytes() == csv_content


# Test function for uploading XLSX files with valid MIME type
def test_upload_xlsx_with_valid_mime_type(tmp_path, monkeypatch):
    """
    Test uploading an XLSX file with a valid MIME type.
    """

    # Override the upload directory for testing
    monkeypatch.setattr(upload_route, "UPLOAD_DIR", tmp_path)

    # Create a sample DataFrame
    df = pd.DataFrame({
        "name": ["Ali", "Sara", "John"],
        "age": [25, 30, 35],
        "salary": [25000, 30000, 35000]
    })

    # Create an Excel file in memory
    excel_buffer = BytesIO()

    df.to_excel(
        excel_buffer,
        index=False,
        engine="openpyxl"
    )

    # Extract Excel file content as bytes
    excel_content = excel_buffer.getvalue()

    # Define the valid XLSX MIME type
    mime_type = (
        "application/vnd.openxmlformats-officedocument."
        "spreadsheetml.sheet"
    )

    # Send a POST request with the Excel file
    response = client.post(
        "/api/v1/upload/",
        files={
            "file": ("sample.xlsx", excel_content, mime_type)
        }
    )

    # Verify the response status code
    assert response.status_code == 201

    # Extract response data
    response_data = response.json()

    # Verify response information
    assert response_data["message"] == "File uploaded successfully."
    assert response_data["original_filename"] == "sample.xlsx"
    assert response_data["file_type"] == "xlsx"

    # Verify that the uploaded file was saved correctly
    stored_file = tmp_path / response_data["stored_filename"]

    assert stored_file.exists()
    assert stored_file.read_bytes() == excel_content


# Test function for uploading files with invalid MIME types
@pytest.mark.parametrize(
    "filename, mime_type",
    [
        ("sample.csv", "application/pdf"),
        ("sample.csv", "image/png"),
        ("sample.xlsx", "text/plain"),
        ("sample.xlsx", "text/csv")
    ]
)
def test_upload_with_invalid_mime_type(
    tmp_path, monkeypatch, filename, mime_type
):
    """
    Test whether the upload API rejects invalid MIME types.
    """

    # Override the upload directory for testing
    monkeypatch.setattr(upload_route, "UPLOAD_DIR", tmp_path)

    # Generate valid file content based on the extension
    if filename.endswith(".csv"):
        file_content = b"name,age\nAli,25\nSara,30"

    else:
        df = pd.DataFrame({
            "name": ["Ali", "Sara"],
            "age": [25, 30]
        })

        excel_buffer = BytesIO()

        df.to_excel(
            excel_buffer,
            index=False,
            engine="openpyxl"
        )

        file_content = excel_buffer.getvalue()

    # Send a POST request with an invalid MIME type
    response = client.post(
        "/api/v1/upload/",
        files={
            "file": (filename, file_content, mime_type)
        }
    )

    # Verify that the request was rejected
    assert response.status_code == 400

    # Verify the error message
    assert "Invalid MIME type" in response.json()["detail"]

    # Verify that no file was saved
    assert list(tmp_path.iterdir()) == []