
import pandas as pd
import pytest

from src.validation.validate import validate_orders


@pytest.fixture
def valid_orders():
    """Load the project's valid sample dataset."""
    return pd.read_csv("data/raw/orders.csv")


def test_valid_orders(valid_orders):
    valid, rejected = validate_orders(valid_orders)

    assert len(valid) == 8
    assert len(rejected) == 0


def test_duplicate_order_ids(valid_orders):
    duplicate_row = valid_orders.iloc[[0]]
    df = pd.concat(
        [valid_orders, duplicate_row],
        ignore_index=True
    )

    valid, rejected = validate_orders(df)

    assert len(valid) == 7
    assert len(rejected) == 2
    assert rejected["rejection_reason"].str.contains(
        "Duplicate order ID"
    ).all()


@pytest.mark.parametrize(
    "column,value,expected_error",
    [
        ("customer_id", None, "Missing value: customer_id"),
        ("quantity", 0, "Invalid quantity"),
        ("quantity", -5, "Invalid quantity"),
        ("unit_price", -100, "Invalid unit price"),
        ("order_status", "pending", "Invalid order status"),
        ("order_date", "invalid-date", "Invalid order date"),
    ]
)
def test_invalid_order_records(
    valid_orders,
    column,
    value,
    expected_error
):
    df = valid_orders.copy()

    df.loc[0, column] = value

    valid, rejected = validate_orders(df)

    assert len(valid) == 7
    assert len(rejected) == 1

    assert expected_error in rejected.iloc[0]["rejection_reason"]


def test_multiple_validation_errors(valid_orders):
    df = valid_orders.copy()

    df.loc[0, "customer_id"] = None
    df.loc[0, "quantity"] = 0
    df.loc[0, "unit_price"] = -100

    valid, rejected = validate_orders(df)

    assert len(valid) == 7
    assert len(rejected) == 1

    reason = rejected.iloc[0]["rejection_reason"]

    assert "Missing value: customer_id" in reason
    assert "Invalid quantity" in reason
    assert "Invalid unit price" in reason


def test_missing_required_column(valid_orders):
    df = valid_orders.drop(columns=["order_id"])

    with pytest.raises(ValueError, match="Missing required columns"):
        validate_orders(df)
