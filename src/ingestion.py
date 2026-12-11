
import pandas as pd

from pathlib import Path
from sqlalchemy import text
from sqlalchemy.exc import SQLAlchemyError

from src.database import engine


# --------------------------------------------------
# 1. PROJECT CONFIGURATION
# --------------------------------------------------

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data" / "raw"


# Import order respects foreign-key dependencies.
# Customers are already imported.

DATASETS = {
    "products": "olist_products_dataset.csv",
    "sellers": "olist_sellers_dataset.csv",
    "category_translations": "product_category_name_translation.csv",
    "orders": "olist_orders_dataset.csv",
    "order_items": "olist_order_items_dataset.csv",
    "payments": "olist_order_payments_dataset.csv",
    "reviews": "olist_order_reviews_dataset.csv",
    "geolocation": "olist_geolocation_dataset.csv"
}


# Columns requiring datetime conversion

DATE_COLUMNS = {
    "orders": [
        "order_purchase_timestamp",
        "order_approved_at",
        "order_delivered_carrier_date",
        "order_delivered_customer_date",
        "order_estimated_delivery_date"
    ],

    "order_items": [
        "shipping_limit_date"
    ],

    "reviews": [
        "review_creation_date",
        "review_answer_timestamp"
    ]
}


# --------------------------------------------------
# 2. LOAD CSV DATA
# --------------------------------------------------

def load_dataset(table_name, filename):

    filepath = DATA_DIR / filename

    if not filepath.exists():
        raise FileNotFoundError(
            f"Dataset not found: {filepath}"
        )

    print(f"Reading {filename}...")

    df = pd.read_csv(filepath)

    # Convert date columns
    for column in DATE_COLUMNS.get(table_name, []):

        original = df[column]

        converted = pd.to_datetime(
            original,
            errors="coerce"
        )

        invalid = original.notna() & converted.isna()

        if invalid.any():
            raise ValueError(
                f"Invalid dates found in "
                f"{table_name}.{column}"
            )

        df[column] = converted

    return df


# --------------------------------------------------
# 3. DATABASE ROW COUNT
# --------------------------------------------------

def get_row_count(connection, table_name):

    query = text(
        f'SELECT COUNT(*) FROM "{table_name}"'
    )

    result = connection.execute(query)

    return result.scalar_one()


# --------------------------------------------------
# 4. VALIDATE EXISTING CUSTOMERS
# --------------------------------------------------

def validate_customers(connection):

    customers_csv = DATA_DIR / (
        "olist_customers_dataset.csv"
    )

    df = pd.read_csv(customers_csv)

    database_count = get_row_count(
        connection,
        "customers"
    )

    csv_count = len(df)

    print("\nChecking existing customers...")

    print("CSV rows:", csv_count)
    print("Database rows:", database_count)

    if csv_count != database_count:
        raise ValueError(
            "Customers row count mismatch. "
            "Resolve before importing dependent tables."
        )

    print("Customers validation successful.")


# --------------------------------------------------
# 5. VALIDATE EMPTY DESTINATION TABLES
# --------------------------------------------------

def validate_empty_tables(connection):

    print("\nChecking destination tables...")

    for table_name in DATASETS:

        count = get_row_count(
            connection,
            table_name
        )

        if count != 0:
            raise ValueError(
                f"Table '{table_name}' already contains "
                f"{count} records. Import stopped."
            )

    print("All destination tables are empty.")


# --------------------------------------------------
# 6. IMPORT DATASET
# --------------------------------------------------

def import_dataset(connection, table_name, filename):

    print("\n" + "=" * 55)
    print(f"IMPORTING: {table_name.upper()}")
    print("=" * 55)

    df = load_dataset(
        table_name,
        filename
    )

    print("Source rows:", len(df))

    # Insert into existing PostgreSQL table.
    # Standard SQLAlchemy insertion is used.
    df.to_sql(
        name=table_name,
        con=connection,
        if_exists="append",
        index=False,
        chunksize=1000
    )

    # Verify database count
    database_count = get_row_count(
        connection,
        table_name
    )

    if database_count != len(df):
        raise ValueError(
            f"Row count mismatch in {table_name}. "
            f"CSV: {len(df)}, DB: {database_count}"
        )

    print(
        f"SUCCESS: {table_name} "
        f"({database_count} rows)"
    )


# --------------------------------------------------
# 7. MAIN INGESTION PIPELINE
# --------------------------------------------------

def run_ingestion():

    print("\nMARKETMIND AI DATA INGESTION")
    print("=" * 55)

    try:

        # One transaction for all eight imports.
        with engine.begin() as connection:

            validate_customers(connection)

            validate_empty_tables(connection)

            for table_name, filename in DATASETS.items():

                import_dataset(
                    connection,
                    table_name,
                    filename
                )

        # Reaching this point means the transaction committed.
        print("\n" + "=" * 55)
        print("ALL DATASETS IMPORTED SUCCESSFULLY!")
        print("=" * 55)

    except (SQLAlchemyError, Exception) as error:

        print("\n" + "=" * 55)
        print("INGESTION FAILED!")
        print("=" * 55)

        print("Error type:", type(error).__name__)
        print("Error message:", str(error)[:3000])

        print(
            "\nThe ingestion transaction was rolled back "
            "if the failure occurred during the transaction."
        )

        raise


# --------------------------------------------------
# 8. EXECUTION
# --------------------------------------------------

if __name__ == "__main__":

    run_ingestion()
