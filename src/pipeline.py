
import json
from pathlib import Path

from src.ingestion.extract import extract_orders
from src.validation.validate import validate_orders
from src.transformation.transform import transform_orders
from src.reporting.save_output import save_parquet


def run_pipeline(
    input_path: str = "data/raw/orders.csv",
    output_dir: str = "data/processed"
) -> dict:

    print("\n========== ETL PIPELINE STARTED ==========\n")

    output_path = Path(output_dir)
    output_path.mkdir(parents=True, exist_ok=True)

    # Step 1: Extract
    orders_df = extract_orders(input_path)

    # Step 2: Validate
    valid_df, rejected_df = validate_orders(orders_df)

    # Step 3: Save rejected records
    if not rejected_df.empty:
        rejected_path = output_path / "rejected_orders.csv"
        rejected_df.to_csv(rejected_path, index=False)
        print(f"Rejected records saved: {rejected_path}")

    # Step 4: Transform valid records
    if valid_df.empty:
        raise ValueError("No valid records available for transformation.")

    transformed_df = transform_orders(valid_df)

    # Step 5: Generate Parquet
    parquet_path = output_path / "orders.parquet"
    save_parquet(transformed_df, str(parquet_path))

    # Step 6: Generate pipeline summary
    summary = {
        "total_records": len(orders_df),
        "valid_records": len(valid_df),
        "rejected_records": len(rejected_df),
        "completed_orders": int(
            (transformed_df["order_status"] == "completed").sum()
        ),
        "total_order_amount": float(
            transformed_df["total_amount"].sum()
        ),
        "recognized_revenue": float(
            transformed_df["recognized_revenue"].sum()
        ),
        "parquet_output": str(parquet_path)
    }

    summary_path = output_path / "pipeline_summary.json"

    with open(summary_path, "w", encoding="utf-8") as file:
        json.dump(summary, file, indent=4)

    print("\n========== PIPELINE SUMMARY ==========")
    print(json.dumps(summary, indent=4))
    print("\n========== ETL PIPELINE COMPLETED ==========\n")

    return summary


if __name__ == "__main__":
    run_pipeline()
