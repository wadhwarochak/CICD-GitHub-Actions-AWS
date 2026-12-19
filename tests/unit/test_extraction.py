
import pandas as pd
import pytest

from src.ingestion.extract import extract_orders


def test_extract_orders_success():
    df = extract_orders("data/raw/orders.csv")

    assert len(df) == 8
    assert "order_id" in df.columns


def test_extract_missing_file():
    with pytest.raises(FileNotFoundError):
        extract_orders("data/raw/missing.csv")


def test_extract_unsupported_file():
    with pytest.raises(ValueError):
        extract_orders("data/raw/orders.txt")


def test_extract_empty_csv(tmp_path):
    empty_file = tmp_path / "empty.csv"
    empty_file.write_text("order_id,customer_id\n")

    with pytest.raises(ValueError):
        extract_orders(str(empty_file))
