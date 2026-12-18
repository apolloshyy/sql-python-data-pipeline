"""
A simple data pipeline:
    1. Read raw sales data from a CSV file
    2. Clean the data
    3. Save the clean data into a SQLite database

Run it with:  python pipeline.py
"""

import sqlite3
from pathlib import Path

import pandas as pd

BASE_DIR = Path(__file__).parent
CSV_PATH = BASE_DIR / "data" / "raw_sales.csv"
DB_PATH = BASE_DIR / "sales.db"
TABLE_NAME = "sales"


def read_data(path):
    """Step 1: Read the CSV file into a table (DataFrame)."""
    df = pd.read_csv(path)
    print(f"Read {len(df)} rows from {path.name}")
    return df


def clean_data(df):
    """Step 2: Clean the data."""
    rows_before = len(df)

    # Remove rows that are exact copies of another row
    df = df.drop_duplicates()
    print(f"Removed {rows_before - len(df)} duplicate rows")

    # Rows without quantity or price are not useful, because we cannot
    # calculate the revenue for them. So we remove them.
    before = len(df)
    df = df.dropna(subset=["quantity", "unit_price"])
    print(f"Removed {before - len(df)} rows with missing quantity or price")

    # For text columns, we keep the row and write "Unknown" instead
    df = df.fillna({"customer_name": "Unknown", "city": "Unknown"})

    # Make sure each column has the correct type
    df["order_date"] = pd.to_datetime(df["order_date"]).dt.strftime("%Y-%m-%d")
    df["quantity"] = df["quantity"].astype(int)
    df["unit_price"] = df["unit_price"].astype(float)

    # Add a new column: revenue = quantity x price
    df["revenue"] = (df["quantity"] * df["unit_price"]).round(2)

    print(f"Clean data has {len(df)} rows")
    return df


def save_to_database(df, db_path, table_name):
    """Step 3: Save the clean data into a SQLite database."""
    with sqlite3.connect(db_path) as connection:
        # if_exists="replace" means: running the script again
        # will not create duplicate data.
        df.to_sql(table_name, connection, if_exists="replace", index=False)
    print(f"Saved the data to table '{table_name}' in {db_path.name}")


def main():
    raw_data = read_data(CSV_PATH)
    clean = clean_data(raw_data)
    save_to_database(clean, DB_PATH, TABLE_NAME)
    print("Done!")


if __name__ == "__main__":
    main()
