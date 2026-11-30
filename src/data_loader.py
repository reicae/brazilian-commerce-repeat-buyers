"""Load raw Olist CSVs and return cleaned tables."""
import pandas as pd

RAW = "data/raw"

def load_customers():
    """Load and clean customers. Standardizes city names."""
    df = pd.read_csv(f"{RAW}/olist_customers_dataset.csv")
    df["customer_city"] = df["customer_city"].str.lower().str.strip()
    return df[[
        "customer_id", "customer_unique_id",
        "customer_zip_code_prefix", "customer_city", "customer_state",
    ]]

def load_orders():
    """Load orders and convert timestamps to datetime."""
    df = pd.read_csv(f"{RAW}/olist_orders_dataset.csv")
    date_cols = [
        "order_purchase_timestamp", "order_approved_at",
        "order_delivered_carrier_date", "order_delivered_customer_date",
        "order_estimated_delivery_date",
    ]
    for c in date_cols:
        df[c] = pd.to_datetime(df[c], errors="coerce")
    return df

def load_payments():
    """Group payments by order_id and sum the payment value."""
    df = pd.read_csv(f"{RAW}/olist_order_payments_dataset.csv")
    return (
        df.groupby("order_id", as_index=False)
          .agg(order_value=("payment_value", "sum"))
    )