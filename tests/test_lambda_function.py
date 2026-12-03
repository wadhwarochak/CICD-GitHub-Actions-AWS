
import csv
from unittest.mock import MagicMock
from unittest.mock import patch
from src.lambda_function import process_s3_event


def test_lambda_processes_s3_event(tmp_path):

    # Mock AWS S3 client
    mock_s3 = MagicMock()

    # Sample CSV data
    csv_content = [
        ["customer_id", "name", "email"],
        ["101", "Rahul", "rahul@test.com"],
        ["102", "Amit", "invalid-email"],
        ["103", "Neha", "neha@test.com"]
    ]

    def mock_download(bucket, key, filename):

        with open(filename, "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerows(csv_content)

    mock_s3.download_file.side_effect = mock_download

    event = {
        "Records": [
            {
                "s3": {
                    "bucket": {"name": "csv-input-dev"},
                    "object": {"key": "incoming/customers.csv"}
                }
            }
        ]
    }

    # Execute Lambda business logic
    result = process_s3_event(event, mock_s3)

    # Verify results
    assert result["status"] == "SUCCESS"
    assert result["processed_files"] == 1

    summary = result["results"][0]

    assert summary["total_records"] == 3
    assert summary["valid_records"] == 2
    assert summary["invalid_records"] == 1

    # Verify S3 interactions
    mock_s3.download_file.assert_called_once()

    assert mock_s3.upload_file.call_count == 2


def test_lambda_ignores_non_incoming_files():

    mock_s3 = MagicMock()

    event = {
        "Records": [
            {
                "s3": {
                    "bucket": {"name": "csv-input-dev"},
                    "object": {"key": "processed/customers_valid.csv"}
                }
            }
        ]
    }

    result = process_s3_event(event, mock_s3)

    assert result["status"] == "SUCCESS"
    assert result["processed_files"] == 0

    mock_s3.download_file.assert_not_called()
    mock_s3.upload_file.assert_not_called()


def test_lambda_decodes_s3_object_key():

    mock_s3 = MagicMock()

    def mock_download(bucket, key, filename):

        with open(filename, "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["customer_id", "name", "email"])
            writer.writerow(["101", "Rahul", "rahul@test.com"])

    mock_s3.download_file.side_effect = mock_download

    event = {
        "Records": [
            {
                "s3": {
                    "bucket": {"name": "csv-input-dev"},
                    "object": {"key": "incoming/customer%20data.csv"}
                }
            }
        ]
    }

    result = process_s3_event(event, mock_s3)

    assert result["processed_files"] == 1

    mock_s3.download_file.assert_called_once()

    args = mock_s3.download_file.call_args[0]

    assert args[1] == "incoming/customer data.csv"





from unittest.mock import patch


def test_get_s3_client():

    with patch("src.lambda_function.boto3.client") as mock_client:

        from src.lambda_function import get_s3_client

        client = get_s3_client()

        mock_client.assert_called_once_with("s3")
        assert client == mock_client.return_value


def test_lambda_handler():

    from src.lambda_function import lambda_handler

    event = {"Records": []}

    with patch(
        "src.lambda_function.process_s3_event"
    ) as mock_process:

        mock_process.return_value = {
            "status": "SUCCESS",
            "processed_files": 0,
            "results": []
        }

        result = lambda_handler(event, None)

        assert result["status"] == "SUCCESS"
        mock_process.assert_called_once_with(event)





def test_lambda_skips_non_incoming_and_processes_incoming(tmp_path):

    from unittest.mock import MagicMock
    from src.lambda_function import process_s3_event
    import csv

    mock_s3 = MagicMock()

    def mock_download(bucket, key, filename):
        with open(filename, "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["customer_id", "name", "email"])
            writer.writerow(["101", "Rahul", "rahul@test.com"])

    mock_s3.download_file.side_effect = mock_download

    event = {
        "Records": [
            {
                "s3": {
                    "bucket": {"name": "csv-input-dev"},
                    "object": {"key": "processed/old.csv"}
                }
            },
            {
                "s3": {
                    "bucket": {"name": "csv-input-dev"},
                    "object": {"key": "incoming/customers.csv"}
                }
            }
        ]
    }

    result = process_s3_event(event, mock_s3)

    assert result["processed_files"] == 1
    assert mock_s3.download_file.call_count == 1




def test_process_s3_event_creates_s3_client():

    from src.lambda_function import process_s3_event

    with patch(
        "src.lambda_function.get_s3_client"
    ) as mock_get_client:

        mock_s3 = mock_get_client.return_value

        result = process_s3_event(
            {"Records": []},
            s3_client=None
        )

        mock_get_client.assert_called_once()

        assert result["status"] == "SUCCESS"
        assert result["processed_files"] == 0
