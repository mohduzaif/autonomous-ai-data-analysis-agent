
import pandas as pd

from app.services.data_profiler import (
    get_dataset_overview, 
    get_column_information, 
    get_missing_value_information, 
    get_duplicate_information,
    get_unique_value_information,
    get_statistical_summary,
    profile_dataset 
)

# Test function for get_dataset_overview
def test_get_dataset_overview():

    # Create a sample DataFrame
    df = pd.DataFrame({
        "name": ["Ali", "Sara", "John"],
        "age": [25, 30, 28],
        "salary": [30000, 40000, 35000], 
        "department": ["IT", "HR", "Finance"]
    })

    # Call the profiling function
    result = get_dataset_overview(df)

    # Verify the result
    assert result["total_rows"] == 3, print("Expected 3 rows")
    assert result["total_columns"] == 4, print("Expected 4 columns")

    print("\nDataset overview:")
    print(result)


# Test function for get_column_information
def test_get_column_information():

    # Create a sample DataFrame
    df = pd.DataFrame({
        "name": ["Ali", "Sara", "John"],
        "age": [25, 30, 28],
        "salary": [30000, 40000, 35000],
        "smoker": ["yes", "no", "no"]
    })

    # Get column information
    result = get_column_information(df)

    # Verify column names and data types
    assert result["name"] == "str"
    assert result["age"] == "int64"
    assert result["salary"] == "int64"
    assert result["smoker"] == "str"

    print("\nColumn information:")
    print(result)


# Test function for get_missing_value_information
def test_get_missing_value_information():

    # Create a sample DataFrame with missing values
    df = pd.DataFrame({
        "name": ["Ali", "Sara", "John", "David"],
        "age": [25, None, 28, 35],
        "salary": [30000, 40000, None, 50000]
    })

    # Get missing-value information
    result = get_missing_value_information(df)

    # Verify missing-value counts
    assert result["name"] == 0, print("Expected 0 missing values in 'name' column")
    assert result["age"] == 1, print("Expected 1 missing value in 'age' column")
    assert result["salary"] == 1, print("Expected 1 missing value in 'salary' column")

    print("\nMissing-value information:")
    print(result)


# Test function for get_duplicate_information
def test_get_duplicate_information():

    # Create a sample DataFrame containing duplicate rows
    df = pd.DataFrame({
        "name": ["Ali", "Sara", "John", "Ali", "David"],
        "age": [25, 30, 28, 25, 35],
        "salary": [30000, 40000, 35000, 30000, 50000]
    })

    # Get duplicate information
    result = get_duplicate_information(df)

    # Verify duplicate count
    assert result["total_duplicate_rows"] == 1

    print("\nDuplicate information:")
    print(result)

# Test function for get_unique_value_information
def test_get_unique_value_information():
     # Create a sample DataFrame
    df = pd.DataFrame({
        "name": ["Ali", "Sara", "John", "David", "Alex"],
        "age": [25, 30, 25, 35, 30],
        "city": ["Delhi", "Mumbai", "Delhi", "Bareilly", "Delhi"], 
        "Gender": ["Male", "Female", "Male", "Male", "Female"], 
        "isMarried": [True, False, True, False, True]
    })

    # Get unique-value information
    result = get_unique_value_information(df)

    # Verify unique-value counts
    assert result["name"] == 5
    assert result["age"] == 3
    assert result["city"] == 3

    print("\nUnique-value information:")
    print(result)

# Test function for get_statistical_summary
def test_get_statistical_summary():
    # Create a sample DataFrame with numerical columns
    df = pd.DataFrame({
        "name": ["Ali", "Sara", "John", "David", "Alex"],
        "age": [25, 30, 28, 35, 40],
        "salary": [30000, 40000, 35000, 50000, 60000],
        "department": ["IT", "HR", "Finance", "IT", "HR"],
        "AnnualBonus": [5000, 7000, 6000, 8000, 9000]
    })

    # Get statistical summary
    result = get_statistical_summary(df)

    # Verify statistical summary values
    assert result["age"]["mean"] == 31.6
    assert result["salary"]["max"] == 60000

    print("\nStatistical summary:")
    print(result)


# Test function for profile_dataset for the complete dataset profiling.
def test_profile_dataset():
    df = pd.DataFrame({
        "name": ["Ali", "Sara", "John", "David", "Alex"],
        "age": [20, 25, 30, 35, 40],
        "salary": [20000, 25000, 30000, 35000, 40000], 
        "department": ["IT", "HR", "Finance", "IT", "HR"],
        "AnnualBonus": [5000, 7000, 6000, 8000, 9000],
        "isMarried": [True, False, True, False, True],  
        "city": ["Delhi", "Mumbai", "Delhi", "Bareilly", "Delhi"]
    })

    result = profile_dataset(df)

    # Verify all six profiling sections exist
    assert "dataset_overview" in result
    assert "column_information" in result
    assert "missing_value_information" in result
    assert "duplicate_information" in result
    assert "unique_value_information" in result
    assert "statistical_summary" in result

    # Verify dataset overview
    assert result["dataset_overview"]["total_rows"] == 5
    assert result["dataset_overview"]["total_columns"] == 7

    # Verify statistical summary
    assert result["statistical_summary"]["age"]["mean"] == 30.0

    print("\nComplete dataset profile:")
    print(result)