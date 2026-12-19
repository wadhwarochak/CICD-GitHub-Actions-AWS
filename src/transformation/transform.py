
import pandas as pd


def transform_orders(df: pd.DataFrame) -> pd.DataFrame:
    """
    Transform validated order records.

    Operations:
    1. Convert order_date to datetime.
    2. Calculate total_amount.
    3. Calculate recognized_revenue for completed orders.

    Returns:
        Transformed DataFrame.
    """

    if df.empty:
        raise ValueError("No valid records available for transformation.")

    transformed_df = df.copy()

    # Convert order date into datetime
    transformed_df["order_date"] = pd.to_datetime(
        transformed_df["order_date"]
    )

    # Calculate total order amount
    transformed_df["total_amount"] = (
        transformed_df["quantity"] *
        transformed_df["unit_price"]
    )

    # Recognize revenue only for completed orders
    transformed_df["recognized_revenue"] = (
        transformed_df["total_amount"].where(
            transformed_df["order_status"] == "completed",
            0
        )
    )

    print(
        f"Successfully transformed "
        f"{len(transformed_df)} order records."
    )

    return transformed_df
