import os
import psycopg2
from pathlib import Path
from dotenv import load_dotenv

# Locate project folder
BASE_DIR = Path(__file__).resolve().parent.parent

# Load environment variables
load_dotenv(BASE_DIR / ".env")


# Create reusable database connection
def get_connection():
    return psycopg2.connect(
        host=os.getenv("DB_HOST"),
        port=os.getenv("DB_PORT"),
        database=os.getenv("DB_NAME"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        connect_timeout=5
    )


# Test database connection
if __name__ == "__main__":

    connection = None

    try:
        connection = get_connection()

        print("PostgreSQL connected successfully!")

        with connection.cursor() as cursor:

            cursor.execute("SELECT current_database();")
            database_name = cursor.fetchone()[0]

            print("Connected Database:", database_name)

            cursor.execute("SELECT version();")
            version = cursor.fetchone()[0]

            print("PostgreSQL Version:", version)

    except psycopg2.Error as error:
        print("Database Connection Failed!")
        print(error)

    finally:
        if connection is not None:
            connection.close()
            print("Database connection closed.")
