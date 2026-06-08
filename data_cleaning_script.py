"""
Sales Analytics Data Cleaning Script

This script cleans a raw Superstore sales CSV file and creates an analysis-ready
file for SQL analysis and Power BI dashboarding.

Input:  data/raw/superstore_sales.csv
Output: data/cleaned/sales_analysis_ready.csv
"""

from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parents[1]
RAW_FILE = BASE_DIR / "data" / "raw" / "superstore_sales.csv"
CLEANED_DIR = BASE_DIR / "data" / "cleaned"
SUMMARY_DIR = BASE_DIR / "data" / "summary"


def clean_column_names(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    df.columns = (
        df.columns
        .str.strip()
        .str.lower()
        .str.replace(" ", "_", regex=False)
        .str.replace("-", "_", regex=False)
        .str.replace("/", "_", regex=False)
        .str.replace(r"[^a-z0-9_]", "", regex=True)
    )
    return df


def create_sales_band(value: float) -> str:
    if pd.isna(value):
        return "Unknown"
    if value < 100:
        return "Low"
    if value < 500:
        return "Medium"
    return "High"


def clean_sales_data(raw_file: Path = RAW_FILE) -> pd.DataFrame:
    if not raw_file.exists():
        raise FileNotFoundError(
            f"Could not find {raw_file}. Place your raw CSV at data/raw/superstore_sales.csv"
        )

    CLEANED_DIR.mkdir(parents=True, exist_ok=True)
    SUMMARY_DIR.mkdir(parents=True, exist_ok=True)

    df = pd.read_csv(raw_file, encoding="latin1")
    df = clean_column_names(df)

    required_columns = ["order_id", "order_date", "ship_date", "customer_id", "product_id", "sales"]
    missing_columns = [col for col in required_columns if col not in df.columns]
    if missing_columns:
        raise ValueError(f"Missing required columns: {missing_columns}")

    df["order_date"] = pd.to_datetime(df["order_date"], errors="coerce")
    df["ship_date"] = pd.to_datetime(df["ship_date"], errors="coerce")
    df["sales"] = pd.to_numeric(df["sales"], errors="coerce")

    df = df.dropna(subset=["order_id", "order_date", "ship_date", "customer_id", "product_id", "sales"])

    df["shipping_days"] = (df["ship_date"] - df["order_date"]).dt.days
    df = df[df["shipping_days"] >= 0]

    df["order_year"] = df["order_date"].dt.year
    df["order_month"] = df["order_date"].dt.month
    df["order_month_year"] = df["order_date"].dt.to_period("M").astype(str)
    df["order_quarter"] = "Q" + df["order_date"].dt.quarter.astype(str)
    df["order_weekday"] = df["order_date"].dt.day_name()
    df["sales_band"] = df["sales"].apply(create_sales_band)

    text_columns = df.select_dtypes(include="object").columns
    for col in text_columns:
        df[col] = df[col].astype(str).str.strip()

    cleaned_file = CLEANED_DIR / "sales_analysis_ready.csv"
    df.to_csv(cleaned_file, index=False)

    monthly_summary = (
        df.groupby("order_month_year", as_index=False)
        .agg(total_sales=("sales", "sum"), total_orders=("order_id", "nunique"))
        .sort_values("order_month_year")
    )
    monthly_summary.to_csv(SUMMARY_DIR / "monthly_sales_summary.csv", index=False)

    if "region" in df.columns:
        region_summary = (
            df.groupby("region", as_index=False)
            .agg(total_sales=("sales", "sum"), total_orders=("order_id", "nunique"))
            .sort_values("total_sales", ascending=False)
        )
        region_summary.to_csv(SUMMARY_DIR / "region_sales_summary.csv", index=False)

    if "category" in df.columns:
        category_summary = (
            df.groupby("category", as_index=False)
            .agg(total_sales=("sales", "sum"), total_orders=("order_id", "nunique"))
            .sort_values("total_sales", ascending=False)
        )
        category_summary.to_csv(SUMMARY_DIR / "category_sales_summary.csv", index=False)

    print(f"Cleaned file saved to: {cleaned_file}")
    print(f"Rows in cleaned dataset: {len(df):,}")
    print(f"Total sales: {df['sales'].sum():,.2f}")
    print(f"Unique orders: {df['order_id'].nunique():,}")
    print(f"Unique customers: {df['customer_id'].nunique():,}")
    print(f"Unique products: {df['product_id'].nunique():,}")

    return df


if __name__ == "__main__":
    clean_sales_data()
