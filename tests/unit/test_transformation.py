
import pandas as pd
import pytest

from src.transformation.transform import transform_orders


@pytest.fixture
def valid_orders():
    return pd.DataFrame([
        {
            "order_id": 1001,
            "customer_id": "C101",
            "order_date": "2026-12-01",
            "product": "Laptop",
            "quantity": 2,
            "unit_price": 500,
            "order_status": "completed"
        },
        {
            "order_id": 1002,
            "customer_id": "C102",
            "order_date": "2026-12-02",
            "product": "Mouse",
            "quantity": 3,
            "unit_price": 100,
            "order_status": "cancelled"
        },
        {
            "order_id": 1003,
            "customer_id": "C103",
            "order_date": "2026-12-03",
            "product": "Keyboard",
            "quantity": 1,
            "unit_price": 1000,
            "order_status": "refunded"
        }
    ])


def test_order_date_conversion(valid_orders):
    transformed = transform_orders(valid_orders)

    assert pd.api.types.is_datetime64_any_dtype(
        transformed["order_date"]
    )


def test_total_amount_calculation(valid_orders):
    transformed = transform_orders(valid_orders)

    assert transformed["total_amount"].tolist() == [
        1000, 300, 1000
    ]


def test_revenue_recognition(valid_orders):
    transformed = transform_orders(valid_orders)

    assert transformed["recognized_revenue"].tolist() == [
        1000, 0, 0
    ]


def test_transformed_columns(valid_orders):
    transformed = transform_orders(valid_orders)

    expected_columns = [
        "total_amount",
        "recognized_revenue"
    ]

    for column in expected_columns:
        assert column in transformed.columns


def test_empty_dataframe():
    empty_df = pd.DataFrame()

    with pytest.raises(
        ValueError,
        match="No valid records available for transformation"
    ):
        transform_orders(empty_df)
