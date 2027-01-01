# Import the necessary libraries and modules
import pandas as pd


# Function to convert Pandas data types into standardized schema types
def map_pandas_dtype_to_schema_type(dtype) -> str:
    """
    Convert Pandas data types into standardized schema data types.

    Args:
        dtype: Pandas data type of a column.

    Returns:
        Standardized schema data type.
    """

    # Convert integer columns
    if pd.api.types.is_integer_dtype(dtype):
        return "INTEGER"

    # Convert floating-point columns
    elif pd.api.types.is_float_dtype(dtype):
        return "FLOAT"

    # Convert datetime columns
    elif pd.api.types.is_datetime64_any_dtype(dtype):
        return "DATETIME"

    # Convert boolean columns
    elif pd.api.types.is_bool_dtype(dtype):
        return "BOOLEAN"

    # Convert string and other text-like columns
    else:
        return "TEXT"


# Function to detect the data types of all dataset columns
def detect_column_data_types(df: pd.DataFrame) -> dict:
   
    """
    Detect and standardize the data type of each column.

    Args:
        df: Pandas DataFrame containing the dataset.

    Returns:
        Dictionary containing column names and standardized data types.
    """

    # Initialize an empty dictionary to store column data types
    column_data_types = {}

    # Iterate through each column in the DataFrame
    for column_name in df.columns:
        dtype = df[column_name].dtype

        column_data_types[column_name] = (
            map_pandas_dtype_to_schema_type(dtype)
        )

    # Return the dictionary containing column names and their standardized data types
    return column_data_types


# Function to detect whether each column allows missing values
def detect_nullable_columns(df: pd.DataFrame) -> dict:
    """
    Detect whether each column contains missing values.

    Args:
        df: Pandas DataFrame containing the dataset.

    Returns:
        Dictionary containing column names and nullable status.
    """

    # Check whether each column contains at least one missing value
    nullable_columns = df.isnull().any().to_dict()

    # Return nullable information
    return nullable_columns


# Function to generate complete dataset schema metadata
def detect_dataset_schema(df: pd.DataFrame, dataset_name: str) -> dict:
    """
    Generate complete schema metadata for the dataset.

    Args:
        df: Pandas DataFrame containing the dataset.
        dataset_name: Name of the dataset.

    Returns:
        Dictionary containing complete dataset schema metadata.
    """

    # Get total number of rows and columns
    total_rows, total_columns = df.shape

    # Detect column data types
    column_data_types = detect_column_data_types(df)

    # Detect nullable columns
    nullable_columns = detect_nullable_columns(df)

    # Create metadata for each column
    columns = []

    for column_name in df.columns:
        columns.append({
            "name": column_name,
            "data_type": column_data_types[column_name],
            "nullable": nullable_columns[column_name]
        })

    # Return complete dataset schema metadata
    return {
        "dataset_name": dataset_name,
        "row_count": total_rows,
        "column_count": total_columns,
        "columns": columns
    }
