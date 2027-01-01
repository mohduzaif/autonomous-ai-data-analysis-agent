# Import the necessary libraries for testing
import logging

import pandas as pd
import pytest

from fastapi.testclient import TestClient

from app.main import app
from app.api.routes import profile as profile_route

# Set up logging for the test module
client = TestClient(app)

# Define a test function to profile a CSV dataset
def test_profile_csv_dataset(tmp_path, monkeypatch):

    # Create a sample CSV dataset
    df = pd.DataFrame({
        "name": ["Ali", "Sara", "John"],
        "age": [20, 25, 30],
        "salary": [20000, 25000, 30000]
    })

    # Save the dataset in the temporary directory
    df.to_csv(tmp_path / "sample.csv", index=False)

    # Use the temporary directory for uploaded files
    monkeypatch.setattr(profile_route, "UPLOAD_DIR", tmp_path)

    # Send a POST request to the API
    response = client.post(
        "/api/v1/profile/",
        json={"file_name": "sample.csv"}
    )

    # # Print the API response for debugging purposes/
    # print("\nAPI Response:", response.json())


    # Verify the response
    assert response.status_code == 200

    # Parse the JSON response and verify the profiling results
    result = response.json()

    # Verify the response message and filename
    assert result["message"] == "Dataset profiled successfully."
    assert result["filename"] == "sample.csv"

    # Verify all six profiling sections
    profile = result["profile"]

    # Verify that all six profiling sections are present in the response
    assert "dataset_overview" in profile
    assert "column_information" in profile
    assert "missing_value_information" in profile
    assert "duplicate_information" in profile
    assert "unique_value_information" in profile
    assert "statistical_summary" in profile

    # Verify dataset dimensions
    assert profile["dataset_overview"]["total_rows"] == 3
    assert profile["dataset_overview"]["total_columns"] == 3

        # Verify automatic schema detection
    assert "schema" in profile

    schema = profile["schema"]

    # Verify dataset schema information
    assert schema["dataset_name"] == "sample"
    assert schema["row_count"] == 3
    assert schema["column_count"] == 3

    # Verify column metadata
    assert schema["columns"] == [
        {
            "name": "name",
            "data_type": "TEXT",
            "nullable": False
        },
        {
            "name": "age",
            "data_type": "INTEGER",
            "nullable": False
        },
        {
            "name": "salary",
            "data_type": "INTEGER",
            "nullable": False
        }
    ]


# Define a test function to handle the case when the dataset is not found
def test_profile_dataset_not_found(tmp_path, monkeypatch):

    # Use the temporary directory for uploaded files
    monkeypatch.setattr(profile_route, "UPLOAD_DIR", tmp_path)

    # Send a POST request to the API with a non-existent dataset
    response = client.post(
        "/api/v1/profile/",
        json={"file_name": "missing.csv"}
    )

    # Verify the response for the dataset not found case
    assert response.status_code == 404
    assert response.json()["detail"] == "Dataset not found."


# Define a test function to handle the case when an unsupported file extension is provided
def test_profile_unsupported_file_extension():

    # Send a POST request to the API with an unsupported file extension
    response = client.post(
        "/api/v1/profile/",
        json={"file_name": "report.txt"}
    )

    # Verify the response for the unsupported file extension case
    assert response.status_code == 400
    assert response.json()["detail"] == (
        "Only CSV and XLSX files are supported."
    )

# Define a test function to handle the case when an empty filename is provided
def test_profile_empty_filename():

    # Send a POST request to the API with an empty filename
    response = client.post(
        "/api/v1/profile/",
        json={"file_name": "   "}
    )
    # Verify the response for the empty filename case
    assert response.status_code == 400
    assert response.json()["detail"] == "Filename cannot be empty."


# Define a test function to handle the case when an invalid filename is provided
def test_profile_unexpected_error(tmp_path, monkeypatch, caplog):

    # Create a valid CSV file
    df = pd.DataFrame({
        "name": ["Ali", "Sara"],
        "age": [20, 25]
    })

    # Save the dataset in the temporary directory
    df.to_csv(tmp_path / "sample.csv", index=False)

    # Use the temporary directory for uploaded files
    monkeypatch.setattr(profile_route, "UPLOAD_DIR", tmp_path)

    # Simulate an unexpected profiling failure
    def mock_profile_failure(df):
        raise RuntimeError("Test profiling failure")
    
    # Monkeypatch the generate_dataset_profile function to simulate a profiling failure
    monkeypatch.setattr(
        profile_route,
        "generate_dataset_profile",
        mock_profile_failure
    )

    # Set the logging level to ERROR to capture error logs during the test
    with caplog.at_level(logging.ERROR):

        # Send a POST request to the API with the valid CSV file
        response = client.post(     
            "/api/v1/profile/",
            json={"file_name": "sample.csv"}
        )

    # Verify that the response status code is 500 (Internal Server Error)
    assert response.status_code == 500

    # Verify that the response contains the expected error message
    assert response.json()["detail"] == (
        "An unexpected error occurred while profiling the dataset."
    )

    # Verify that the error message is logged
    assert "Dataset profiling failed." in caplog.text
    assert "Test profiling failure" in caplog.text