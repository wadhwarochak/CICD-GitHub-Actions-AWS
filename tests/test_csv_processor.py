
import csv

from src.csv_processor import process_csv


def test_process_csv(tmp_path):

    input_file = tmp_path / "customers.csv"
    valid_file = tmp_path / "valid_customers.csv"
    invalid_file = tmp_path / "invalid_customers.csv"

    # Create sample input
    with open(input_file, "w", newline="") as file:
        writer = csv.writer(file)

        writer.writerow(["customer_id", "name", "email"])

        writer.writerow(["101", "Rahul", "rahul@test.com"])
        writer.writerow(["102", "Amit", "amit@test.com"])
        writer.writerow(["103", "Neha", "invalid-email"])
        writer.writerow(["104", "Priya", "priya@test.com"])
        writer.writerow(["103", "Amit Sharma", "amit.sharma@test.com"])
        writer.writerow(["105", "", "missingname@test.com"])

    result = process_csv(
        str(input_file),
        str(valid_file),
        str(invalid_file)
    )

    assert result["total_records"] == 6
    assert result["valid_records"] == 3
    assert result["invalid_records"] == 3

    assert valid_file.exists()
    assert invalid_file.exists()


def test_empty_csv(tmp_path):

    input_file = tmp_path / "empty.csv"
    valid_file = tmp_path / "valid.csv"
    invalid_file = tmp_path / "invalid.csv"

    input_file.write_text(
        "customer_id,name,email\n",
        encoding="utf-8"
    )

    result = process_csv(
        str(input_file),
        str(valid_file),
        str(invalid_file)
    )

    assert result["total_records"] == 0
    assert result["valid_records"] == 0
    assert result["invalid_records"] == 0
