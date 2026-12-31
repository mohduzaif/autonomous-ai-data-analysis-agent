
# Import the required libraries
import pandas as pd

from app.services.data_processor import load_dataset


# Test function to validate the load_dataset function
def test_load_dataset(tmp_path):

    # Create a sample dataset
    sample_data = pd.DataFrame({
        "name": ["Ali", "Sara", "John"],
        "age": [20, 25, 30],
        "salary": [20000, 25000, 30000]
    })

    # Define the temporary Excel file path
    file_path = tmp_path / "sample_data.xlsx"

    # Save the sample dataset as an Excel file
    sample_data.to_excel(file_path, index=False)

    # Load the dataset using the load_dataset function
    df = load_dataset(file_path)

    # Verify that the dataset loaded successfully
    assert df is not None
    assert not df.empty
    assert len(df.columns) > 0

    # Verify the dataset dimensions
    assert df.shape == (3, 3)

    # Verify the column names
    assert df.columns.tolist() == ["name", "age", "salary"]

    print("\nDataset loaded successfully!")

    # Print the first five rows
    print("\nFirst five rows:")
    print(df.head())

    # Print the dataset shape
    print("\nDataset shape:")
    print(df.shape)

    # Print the column names
    print("\nColumn names:")
    print(df.columns.tolist())

    # Print the data types
    print("\nData types:")
    print(df.dtypes)
