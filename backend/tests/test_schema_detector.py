
# Import necessary modules
import pandas as pd

# Import the schema detection functions from the schema_detector module
from app.services.schema_detector import (
    detect_column_data_types,
    detect_nullable_columns,
    detect_dataset_schema
)


# Test function for detecting column data types
def test_detect_column_data_types():
    # Create a sample dataset
    df = pd.DataFrame({
        "order_id": [101, 102, 103],
        "customer_name": ["John", "Alice", "David"],
        "revenue": [2500.50, 1800.75, 3000.00]
    })

    # Call the schema detection function
    result = detect_column_data_types(df)

    # Verify the detected data types
    assert result == {
        "order_id": "INTEGER",
        "customer_name": "TEXT",
        "revenue": "FLOAT"
    }


# Test function for detecting nullable columns
def test_detect_nullable_columns():
    # Create a sample dataset with missing values
    df = pd.DataFrame({
        "order_id": [101, 102, 103],
        "customer_name": ["John", "Alice", None],
        "revenue": [2500.50, 1800.75, 3000.00],
        "region": ["North", None, "South"]
    })

    # Call the nullable detection function
    result = detect_nullable_columns(df)

    # Verify the nullable information
    assert result == {
        "order_id": False,
        "customer_name": True,
        "revenue": False,
        "region": True
    }


# Test function for detecting complete dataset schema
def test_detect_dataset_schema():
    # Create a sample dataset
    df = pd.DataFrame({
        "order_id": [101, 102],
        "customer_name": ["John", None],
        "revenue": [2500.50, 1800.75]
    })

    # Call the schema detection function
    result = detect_dataset_schema(df, "sales")

    # Verify the complete schema metadata
    assert result == {
        "dataset_name": "sales",
        "row_count": 2,
        "column_count": 3,
        "columns": [
            {
                "name": "order_id",
                "data_type": "INTEGER",
                "nullable": False
            },
            {
                "name": "customer_name",
                "data_type": "TEXT",
                "nullable": True
            },
            {
                "name": "revenue",
                "data_type": "FLOAT",
                "nullable": False
            }
        ]
    }