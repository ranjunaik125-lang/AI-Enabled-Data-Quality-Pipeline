from database import get_connection

# Connect to PostgreSQL
connection = get_connection()

try:
    with connection.cursor() as cursor:

        # Create customer table
        create_table_query = """
        CREATE TABLE IF NOT EXISTS customers (
            customer_id INTEGER PRIMARY KEY,
            name VARCHAR(100),
            age INTEGER CHECK (age BETWEEN 0 AND 120),
            email VARCHAR(255),
            city VARCHAR(100),
            salary NUMERIC(12, 2) CHECK (salary >= 0),
            review_status VARCHAR(30)
        );
        """

        cursor.execute(create_table_query)

        # Save database changes
        connection.commit()

        print("Customers table created successfully!")

finally:
    connection.close()
    print("Database connection closed.")
