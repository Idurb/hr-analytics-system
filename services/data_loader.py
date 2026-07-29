from pathlib import Path

import pandas as pd


BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"


def load_csv(file_name: str) -> pd.DataFrame:
    """
    Load a CSV file from the data directory.

    Args:
        file_name: Name of the CSV file.

    Returns:
        Loaded Pandas DataFrame.

    Raises:
        FileNotFoundError: When the requested CSV file does not exist.
        ValueError: When the CSV file cannot be parsed.
    """
    file_path = DATA_DIR / file_name

    if not file_path.exists():
        raise FileNotFoundError(
            f"CSV file not found: {file_path}"
        )

    try:
        return pd.read_csv(file_path)
    except pd.errors.EmptyDataError as exc:
        raise ValueError(
            f"The CSV file is empty: {file_name}"
        ) from exc
    except pd.errors.ParserError as exc:
        raise ValueError(
            f"Invalid CSV format: {file_name}"
        ) from exc


def load_all_data() -> dict[str, pd.DataFrame]:
    """
    Load all HR datasets.

    Returns:
        Dictionary containing employees, departments,
        attendance, and salary DataFrames.
    """
    file_mapping = {
        "employees": "employees.csv",
        "departments": "departments.csv",
        "attendance": "attendance.csv",
        "salary": "salary.csv",
    }

    return {
        dataset_name: load_csv(file_name)
        for dataset_name, file_name in file_mapping.items()
    }