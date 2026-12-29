
# Import the required libraries
from pathlib import Path

from app.services.data_processor import load_dataset


# Get the project root directory
PROJECT_ROOT = Path(__file__).resolve().parents[2]


# Test function to validate the load_dataset function
def test_load_dataset():

    # Define the file path to the dataset
    file_path = PROJECT_ROOT / "data" / "uploads" / "sample_data.xlsx"

    # Load the dataset using the load_dataset function
    df = load_dataset(file_path)

    # Verify that the dataset loaded successfully
    assert df is not None
    assert not df.empty
    assert len(df.columns) > 0

    print("\nDataset loaded successfully!")

    # Print the first five rows of the dataset
    print("\nFirst five rows:")
    print(df.head())

    # Print the shape of the dataset
    print("\nDataset shape:")
    print(df.shape)

    # Print the column names
    print("\nColumn names:")
    print(df.columns.tolist())

    # Print the data types
    print("\nData types:")
    print(df.dtypes)
