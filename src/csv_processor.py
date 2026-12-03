
import csv
import os

from src.validator import validate_records


def read_csv(file_path):
    """Read CSV file and return records as dictionaries."""

    with open(file_path, mode="r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        return list(reader)


def write_csv(file_path, records, fieldnames):
    """Write records into a CSV file."""

    os.makedirs(os.path.dirname(file_path) or ".", exist_ok=True)

    with open(file_path, mode="w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(records)


def process_csv(input_file, valid_output, invalid_output):
    """Read, validate and separate customer records."""

    records = read_csv(input_file)

    valid_records, invalid_records = validate_records(records)

    # Write valid records
    if records:
        fieldnames = list(records[0].keys())
    else:
        fieldnames = ["customer_id", "name", "email"]

    write_csv(valid_output, valid_records, fieldnames)

    # Write invalid records with error reasons
    invalid_fieldnames = fieldnames + ["error_reason"]

    invalid_output_records = []

    for item in invalid_records:
        record = item["record"].copy()
        record["error_reason"] = "; ".join(item["errors"])
        invalid_output_records.append(record)

    write_csv(invalid_output, invalid_output_records, invalid_fieldnames)

    return {
        "total_records": len(records),
        "valid_records": len(valid_records),
        "invalid_records": len(invalid_records)
    }
