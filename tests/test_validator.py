
from src.validator import validate_email, validate_records


def test_valid_email():
    assert validate_email("rahul@test.com") is True


def test_invalid_email():
    assert validate_email("rahul_invalid") is False


def test_valid_customer_record():

    records = [
        {
            "customer_id": "101",
            "name": "Rahul",
            "email": "rahul@test.com"
        }
    ]

    valid, invalid = validate_records(records)

    assert len(valid) == 1
    assert len(invalid) == 0


def test_missing_customer_name():

    records = [
        {
            "customer_id": "102",
            "name": "",
            "email": "amit@test.com"
        }
    ]

    valid, invalid = validate_records(records)

    assert len(valid) == 0
    assert len(invalid) == 1


def test_duplicate_customer_id():

    records = [
        {
            "customer_id": "103",
            "name": "Amit",
            "email": "amit@test.com"
        },
        {
            "customer_id": "103",
            "name": "Amit Sharma",
            "email": "amit.sharma@test.com"
        }
    ]

    valid, invalid = validate_records(records)

    assert len(valid) == 1
    assert len(invalid) == 1
    assert "Duplicate customer_id" in invalid[0]["errors"]


def test_invalid_customer_email():

    records = [
        {
            "customer_id": "104",
            "name": "Neha",
            "email": "invalid-email"
        }
    ]

    valid, invalid = validate_records(records)

    assert len(valid) == 0
    assert len(invalid) == 1
