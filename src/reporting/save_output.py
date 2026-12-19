
from pathlib import Path

import pandas as pd


def save_parquet(
    df: pd.DataFrame,
    output_path: str
) -> None:
    """Save transformed records as a Parquet file."""

    destination = Path(output_path)

    destination.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    df.to_parquet(
        destination,
        engine="pyarrow",
        index=False
    )

    print(f"Parquet file saved: {destination}")
    print(f"Records written: {len(df)}")
