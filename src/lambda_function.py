
import os
import tempfile
from pathlib import Path
from urllib.parse import unquote_plus

import boto3

from src.csv_processor import process_csv


def get_s3_client():
    """Create an AWS S3 client."""
    return boto3.client("s3")


def process_s3_event(event, s3_client=None):
    """Process CSV files received through S3 events."""

    if s3_client is None:
        s3_client = get_s3_client()

    results = []

    for record in event.get("Records", []):

        bucket = record["s3"]["bucket"]["name"]

        key = unquote_plus(record["s3"]["object"]["key"])

        # Process only incoming files.
        if not key.startswith("incoming/"):
            continue

        filename = Path(key).name
        file_stem = Path(filename).stem

        with tempfile.TemporaryDirectory() as temp_dir:

            input_file = os.path.join(temp_dir, filename)
            valid_file = os.path.join(
                temp_dir, f"{file_stem}_valid.csv"
            )
            invalid_file = os.path.join(
                temp_dir, f"{file_stem}_invalid.csv"
            )

            # Download CSV from S3.
            s3_client.download_file(
                bucket,
                key,
                input_file
            )

            # Process CSV using existing business logic.
            summary = process_csv(
                input_file,
                valid_file,
                invalid_file
            )

            # Upload valid records.
            valid_key = f"processed/{file_stem}_valid.csv"

            s3_client.upload_file(
                valid_file,
                bucket,
                valid_key
            )

            # Upload invalid records.
            invalid_key = f"rejected/{file_stem}_invalid.csv"

            s3_client.upload_file(
                invalid_file,
                bucket,
                invalid_key
            )

            results.append({
                "input_file": key,
                "valid_output": valid_key,
                "invalid_output": invalid_key,
                **summary
            })

    return {
        "status": "SUCCESS",
        "processed_files": len(results),
        "results": results
    }


def lambda_handler(event, context):
    """AWS Lambda entry point."""

    result = process_s3_event(event)

    print(f"Processing summary: {result}")

    return result
