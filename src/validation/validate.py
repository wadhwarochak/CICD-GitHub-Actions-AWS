
import pandas as pd


REQUIRED_COLUMNS = [
    "order_id",
    "customer_id",
    "order_date",
    "product",
    "quantity",
    "unit_price",
    "order_status",
]

VALID_STATUSES = [
    "completed",
    "cancelled",
    "refunded",
]


def validate_orders(df: pd.DataFrame):
    """
    Validate order records and separate valid and rejected records.

    Returns:
        valid_df: Records that pass all validations.
        rejected_df: Records that fail one or more validations.
    """

    missing_columns = [
        col for col in REQUIRED_COLUMNS
        if col not in df.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Missing required columns: {missing_columns}"
        )

    df = df.copy()
    errors = [[] for _ in range(len(df))]

    def add_error(mask, message):
        for position, invalid in enumerate(mask):
            if invalid:
                errors[position].append(message)

    # Missing value validation
    for column in REQUIRED_COLUMNS:
        add_error(
            df[column].isna(),
            f"Missing value: {column}"
        )

    # Duplicate order ID validation
    add_error(
        df["order_id"].duplicated(keep=False),
        "Duplicate order ID"
    )

    # Quantity validation
    quantity = pd.to_numeric(
        df["quantity"], errors="coerce"
    )

    add_error(
        quantity.isna() | (quantity <= 0),
        "Invalid quantity"
    )

    # Unit price validation
    unit_price = pd.to_numeric(
        df["unit_price"], errors="coerce"
    )

    add_error(
        unit_price.isna() | (unit_price < 0),
        "Invalid unit price"
    )

    # Order status validation
    add_error(
        ~df["order_status"].isin(VALID_STATUSES),
        "Invalid order status"
    )

    # Order date validation
    order_dates = pd.to_datetime(
    df["order_date"],
    format="%Y-%m-%d",
    errors="coerce"
    )

    add_error(
        order_dates.isna(),
        "Invalid order date"
    )

    # Separate valid and rejected records
    valid_mask = [len(error) == 0 for error in errors]

    valid_df = df.loc[valid_mask].copy()

    rejected_df = df.loc[
        [not valid for valid in valid_mask]
    ].copy()

    rejected_df["rejection_reason"] = [
        "; ".join(errors[position])
        for position, valid in enumerate(valid_mask)
        if not valid
    ]

    print(f"Valid records: {len(valid_df)}")
    print(f"Rejected records: {len(rejected_df)}")

    return valid_df, rejected_df
