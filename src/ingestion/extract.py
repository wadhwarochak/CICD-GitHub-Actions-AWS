
from pathlib import Path

import pandas as pd


def extract_orders(file_path: str) -> pd.DataFrame:
    """
    Extract order records from a CSV file.
    """

    source_file = Path(file_path)

    # First check file extension
    if source_file.suffix.lower() != ".csv":
        raise ValueError("Only CSV files are supported.")

    # Then check whether file exists
    if not source_file.exists():
        raise FileNotFoundError(
            f"Source file not found: {source_file}"
        )

    df = pd.read_csv(source_file)

    if df.empty:
        raise ValueError("Source CSV contains no records.")

    print(f"Extracted {len(df)} order records.")

    return df
