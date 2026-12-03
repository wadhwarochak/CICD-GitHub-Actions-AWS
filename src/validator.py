
import re


REQUIRED_FIELDS = ["customer_id", "name", "email"]


def validate_email(email):
    """Validate customer email format."""

    pattern = r"^[\w.+-]+@[\w-]+\.[\w.-]+$"

    return bool(re.match(pattern, email))


def validate_records(records):
    """
    Validate customer records.

    Returns:
        valid_records: List of valid customer records
        invalid_records: List of invalid records with error reasons
    """

    valid_records = []
    invalid_records = []
    seen_customer_ids = set()

    for record in records:

        errors = []

        # Check mandatory fields
        for field in REQUIRED_FIELDS:
            if not record.get(field) or not str(record[field]).strip():
                errors.append(f"Missing mandatory field: {field}")

        customer_id = str(record.get("customer_id", "")).strip()

        # Check duplicate customer IDs
        if customer_id:
            if customer_id in seen_customer_ids:
                errors.append("Duplicate customer_id")
            else:
                seen_customer_ids.add(customer_id)

        # Validate email
        email = str(record.get("email", "")).strip()

        if email and not validate_email(email):
            errors.append("Invalid email format")

        if errors:
            invalid_records.append({
                "record": record,
                "errors": errors
            })
        else:
            valid_records.append(record)

    return valid_records, invalid_records
