# Import the required library
import pandas as pd


# Function to generate basic dataset overview
def get_dataset_overview(df: pd.DataFrame) -> dict:
    """
    Generate a basic overview of the dataset.

    Args:
        df: Pandas DataFrame containing the dataset.

    Returns:
        Dictionary containing dataset overview information.
    """

    # Get total number of rows and columns from the DataFrame
    total_rows, total_columns = df.shape

    # Return dataset overview as a dictionary
    return {
        "total_rows": total_rows,
        "total_columns": total_columns
    }


# Function to get column information about the dataset
def get_column_information(df: pd.DataFrame) -> dict:
    """
    Get the names and data types of all dataset columns.
    """

    # Get the data types of each column and convert to a dictionary
    column_information = df.dtypes.astype(str).to_dict()

    # Return the column information as a dictionary
    return column_information


# Get the missing values from each column of the dataset(DataFrame)
def get_missing_value_information(df: pd.DataFrame) -> dict:
    """
    Identify missing values in each dataset column.
    """

    # Count missing values in every column
    missing_values = df.isnull().sum()

    # Convert the result into a dictionary
    return missing_values.to_dict()


# Get the duplicate records from the dataset(DataFrame)
def get_duplicate_information(df: pd.DataFrame) -> dict:
    """
    Identify duplicate records in the dataset.
    """

    # Count duplicate rows
    duplicate_count = df.duplicated().sum()

    # Return duplicate information
    return {
        "total_duplicate_rows": int(duplicate_count)
    }

# Get the unique values from each column of the dataset(DataFrame)
def get_unique_value_information(df: pd.DataFrame) -> dict:
    """
    Count unique values in each dataset column.
    """

    # Count unique values in every column
    unique_values = df.nunique()

    # Convert results into a dictionary
    return unique_values.to_dict()


# Get the statistical summary of numerical columns in the dataset(DataFrame)
def get_statistical_summary(df: pd.DataFrame) -> dict:
    """
    Generate statistical summaries for numerical columns.
    """

    # Select numerical columns
    numeric_df = df.select_dtypes(include="number")

    # Generate statistical summary
    statistical_summary = numeric_df.describe()

    # Convert summary into a dictionary
    return statistical_summary.to_dict()


# Generate a complete profile of the dataset(DataFrame)
def profile_dataset(df: pd.DataFrame) -> dict:
    """
    Generate a complete profile of the given dataset.
    """
    return {
        "dataset_overview": get_dataset_overview(df),
        "column_information": get_column_information(df),
        "missing_value_information": get_missing_value_information(df),
        "duplicate_information": get_duplicate_information(df),
        "unique_value_information": get_unique_value_information(df),
        "statistical_summary": get_statistical_summary(df)
    }