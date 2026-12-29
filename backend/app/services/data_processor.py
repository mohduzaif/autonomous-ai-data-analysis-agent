
from pathlib import Path
import pandas as pd

# This is function to responsible for loading the dataset.
def load_dataset(file_path: str) -> pd.DataFrame:
    """
    Load a CSV or XLSX dataset into a Pandas DataFrame.
    """

    path = Path(file_path)

    # Check whether the file exists
    if not path.exists():
        raise FileNotFoundError(
            f"Dataset not found: {path}"
        )

    # Extract file extension
    file_extension = path.suffix.lower()

    try:
        # Read CSV file
        if file_extension == ".csv":
            df = pd.read_csv(path, encoding="utf-8-sig")

        # Read Excel file
        elif file_extension == ".xlsx":
            df = pd.read_excel(path, engine="openpyxl")

        # Reject unsupported formats
        else:
            raise ValueError(
                "Only CSV and XLSX files are supported."
            )

        # Return processed DataFrame
        return df

    except (FileNotFoundError, ValueError):
        raise

    except Exception as exc:
        raise ValueError(
            f"Failed to process dataset: {exc}"
        ) from exc
