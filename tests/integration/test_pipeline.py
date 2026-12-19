
import json
import pandas as pd

from src.pipeline import run_pipeline


def test_complete_etl_pipeline(tmp_path):
    # Arrange: create temporary output directory
    output_dir = tmp_path / "processed"

    # Act: execute the complete ETL pipeline
    summary = run_pipeline(
        input_path="data/raw/orders.csv",
        output_dir=str(output_dir)
    )

    # Assert: verify pipeline summary
    assert summary["total_records"] == 8
    assert summary["valid_records"] == 8
    assert summary["rejected_records"] == 0
    assert summary["completed_orders"] == 6
    assert summary["total_order_amount"] == 93500.0
    assert summary["recognized_revenue"] == 88000.0

    # Assert: verify Parquet output
    parquet_file = output_dir / "orders.parquet"

    assert parquet_file.exists()

    result_df = pd.read_parquet(parquet_file)

    assert len(result_df) == 8
    assert "total_amount" in result_df.columns
    assert "recognized_revenue" in result_df.columns

    # Assert: verify JSON summary
    summary_file = output_dir / "pipeline_summary.json"

    assert summary_file.exists()

    with open(summary_file, encoding="utf-8") as file:
        saved_summary = json.load(file)

    assert saved_summary["total_records"] == 8
    assert saved_summary["recognized_revenue"] == 88000.0
