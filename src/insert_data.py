import pandas as pd
from pathlib import Path
from database import get_connection

# Locate project folder
BASE_DIR = Path(__file__).resolve().parent.parent

# Load cleaned customer dataset
df = pd.read_csv(
    BASE_DIR / "data/cleaned_customers.csv"
)

# Convert missing values into Python None
df = df.astype(object).where(pd.notna(df), None)

# Connect to PostgreSQL
connection = get_connection()

try:
    with connection.cursor() as cursor:

        # SQL query to insert customer records
        insert_query = """
        INSERT INTO customers (
            customer_id,
            name,
            age,
            email,
            city,
            salary,
            review_status
        )
        VALUES (%s, %s, %s, %s, %s, %s, %s)

        ON CONFLICT (customer_id)
        DO UPDATE SET
            name = EXCLUDED.name,
            age = EXCLUDED.age,
            email = EXCLUDED.email,
            city = EXCLUDED.city,
            salary = EXCLUDED.salary,
            review_status = EXCLUDED.review_status;
        """

        # Process each customer record
        for row in df.itertuples(index=False):

            values = (
                int(row.customer_id),
                row.name,
                int(row.age) if row.age is not None else None,
                row.email,
                row.city,
                row.salary,
                row.review_status
            )

            cursor.execute(insert_query, values)

        # Save database changes
        connection.commit()

        print("Customer data saved successfully!")
        print("Total Records Processed:", len(df))

except Exception:
    connection.rollback()
    raise

finally:
    connection.close()
    print("Database connection closed.")
