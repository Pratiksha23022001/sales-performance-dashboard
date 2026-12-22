"""Sample Superstore cleaning, validation and EDA pipeline.
Place Kaggle's Sample - Superstore.csv in data/ and run: python src/run_pipeline.py
"""
from pathlib import Path
import sqlite3
import pandas as pd
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
SOURCE = DATA / "Sample - Superstore.csv"
IMAGE_DIR = ROOT / "images"

REQUIRED = {
    "Row ID", "Order ID", "Order Date", "Ship Date", "Ship Mode",
    "Customer ID", "Customer Name", "Segment", "Country", "City",
    "State", "Postal Code", "Region", "Product ID", "Category",
    "Sub-Category", "Product Name", "Sales", "Quantity", "Discount", "Profit"
}

def main():
    if not SOURCE.exists():
        raise FileNotFoundError(
            f"Place Sample - Superstore.csv at {SOURCE}. Download it from "
            "https://www.kaggle.com/datasets/vivek468/superstore-dataset-final"
        )
    raw = pd.read_csv(SOURCE, encoding="latin1")
    missing_columns = REQUIRED - set(raw.columns)
    if missing_columns:
        raise ValueError(f"Unexpected schema. Missing columns: {sorted(missing_columns)}")

    exact_duplicates = int(raw.duplicated().sum())
    df = raw.copy()
    df.columns = [c.strip().lower().replace(" ", "_").replace("-", "_") for c in df.columns]

    text_columns = [
        "row_id", "order_id", "ship_mode", "customer_id", "customer_name",
        "segment", "country", "city", "state", "postal_code", "region",
        "product_id", "category", "sub_category", "product_name"
    ]
    for col in text_columns:
        df[col] = df[col].astype("string").str.strip()
    for col in ["order_date", "ship_date"]:
        df[col] = pd.to_datetime(df[col], format="%m/%d/%Y", errors="coerce")
    for col in ["sales", "quantity", "discount", "profit"]:
        df[col] = pd.to_numeric(df[col], errors="coerce")

    if df.isna().any().any():
        raise ValueError("Missing or invalid values detected. Inspect the source before proceeding.")
    if (df["sales"] < 0).any() or (df["quantity"] <= 0).any():
        raise ValueError("Unexpected negative sales or non-positive quantity.")
    if not df["discount"].between(0, 1).all():
        raise ValueError("Discount must be between 0 and 1.")

    # One row is an order line. Do not deduplicate by Order ID.
    df["order_date"] = df["order_date"].dt.strftime("%Y-%m-%d")
    df["ship_date"] = df["ship_date"].dt.strftime("%Y-%m-%d")
    df.to_csv(DATA / "superstore_clean.csv", index=False)

    db_path = DATA / "superstore_analysis.db"
    if db_path.exists():
        db_path.unlink()
    with sqlite3.connect(db_path) as con:
        df.to_sql("superstore_clean", con, index=False, if_exists="replace")
        assert con.execute("SELECT COUNT(*) FROM superstore_clean").fetchone()[0] == len(df)

    def export(group_cols, file_name):
        result = (df.groupby(group_cols, as_index=False)
                    .agg(sales=("sales", "sum"), profit=("profit", "sum"),
                         order_lines=("row_id", "count")))
        result["profit_margin"] = result["profit"] / result["sales"]
        result.to_csv(DATA / file_name, index=False)
        return result

    category = export(["category"], "superstore_category_performance.csv")
    region = export(["region"], "superstore_region_performance.csv")
    segment = (df.groupby("segment", as_index=False)
                 .agg(sales=("sales", "sum"), profit=("profit", "sum"),
                      customers=("customer_id", "nunique"), orders=("order_id", "nunique")))
    segment.to_csv(DATA / "superstore_segment_performance.csv", index=False)

    monthly = (df.assign(order_month=pd.to_datetime(df["order_date"]).dt.to_period("M").astype(str))
                 .groupby("order_month", as_index=False)
                 .agg(sales=("sales", "sum"), profit=("profit", "sum")))
    monthly.to_csv(DATA / "superstore_monthly_trend.csv", index=False)

    discount = (df.groupby("discount", as_index=False)
                  .agg(order_lines=("row_id", "count"), sales=("sales", "sum"), profit=("profit", "sum")))
    discount["profit_margin"] = discount["profit"] / discount["sales"]
    discount.to_csv(DATA / "superstore_discount_analysis.csv", index=False)

    summary = pd.DataFrame([{
        "rows": len(df), "columns": len(df.columns), "exact_duplicate_rows": exact_duplicates,
        "distinct_orders": df["order_id"].nunique(),
        "distinct_customers": df["customer_id"].nunique(),
        "distinct_products": df["product_id"].nunique(),
        "total_sales": df["sales"].sum(), "total_profit": df["profit"].sum(),
        "profit_margin": df["profit"].sum() / df["sales"].sum(),
        "average_discount": df["discount"].mean(), "units_sold": df["quantity"].sum(),
        "loss_making_order_lines": int((df["profit"] < 0).sum()),
        "min_order_date": df["order_date"].min(), "max_order_date": df["order_date"].max()
    }])
    summary.to_csv(DATA / "superstore_kpi_summary.csv", index=False)

    IMAGE_DIR.mkdir(exist_ok=True)
    fig, axes = plt.subplots(1, 3, figsize=(16, 5))
    axes[0].bar(category["category"], category["sales"])
    axes[0].set_title("Sales by category")
    axes[1].bar(region["region"], region["profit"])
    axes[1].set_title("Profit by region")
    axes[2].plot(monthly["order_month"], monthly["sales"])
    axes[2].set_title("Monthly sales trend")
    axes[2].tick_params(axis="x", rotation=70)
    fig.tight_layout()
    fig.savefig(IMAGE_DIR / "preview.png", dpi=150, bbox_inches="tight")
    plt.close(fig)

    print("SUPERSTORE PIPELINE COMPLETED")
    print(f"Rows: {len(df):,} | Columns: {len(df.columns)}")
    print(f"Exact duplicate rows: {exact_duplicates}")
    print(f"Distinct orders: {df['order_id'].nunique():,}")
    print(f"Sales total: {df['sales'].sum():,.2f}")
    print(f"Profit total: {df['profit'].sum():,.2f}")
    print(f"Profit margin: {df['profit'].sum() / df['sales'].sum():.2%}")
    print(f"Negative-profit order lines: {(df['profit'] < 0).sum():,}")

if __name__ == "__main__":
    main()
