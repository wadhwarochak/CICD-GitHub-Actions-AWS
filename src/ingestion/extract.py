
from pathlib import Path

import pandas as pd


def extract_orders(file_path: str) -> pd.DataFrame:
    """
    Extract order records from a CSV file.

    Args:
        file_path: Path to the source CSV file.

    Returns:
        pandas DataFrame containing order records.
    """
    source_file = Path(file_path)

    if not source_file.exists():
        raise FileNotFoundError(
            f"Source file not found: {source_file}"
        )

    if source_file.suffix.lower() != ".csv":
        raise ValueError("Only CSV files are supported.")

    df = pd.read_csv(source_file)

    if df.empty:
        raise ValueError("Source CSV contains no records.")

    print(f"Extracted {len(df)} order records.")

    return df
