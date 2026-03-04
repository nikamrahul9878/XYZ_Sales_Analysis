import sqlite3
import logging
from pathlib import Path

# ==============================
# Configuration
# ==============================

DB_NAME = "database.sqlite"
DB_PATH = Path(DB_NAME)

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

# ==============================
# Database Setup Functions
# ==============================

def get_connection():
    """
    Create a database connection with foreign keys enabled.
    """
    try:
        conn = sqlite3.connect(DB_PATH)
        conn.execute("PRAGMA foreign_keys = ON;")
        logging.info("Database connection established.")
        return conn
    except sqlite3.Error as e:
        logging.error(f"Failed to connect to database: {e}")
        raise


def drop_tables(conn):
    """
    Drop existing tables to ensure idempotent setup.
    """
    cursor = conn.cursor()

    cursor.execute("DROP TABLE IF EXISTS Orders;")
    cursor.execute("DROP TABLE IF EXISTS Sales;")
    cursor.execute("DROP TABLE IF EXISTS Items;")
    cursor.execute("DROP TABLE IF EXISTS Customer;")

    logging.info("Existing tables dropped.")


def create_tables(conn):
    """
    Create required tables with constraints.
    """
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE Customer (
        customer_id INTEGER PRIMARY KEY,
        age INTEGER NOT NULL CHECK(age > 0)
    );
    """)

    cursor.execute("""
    CREATE TABLE Items (
        item_id INTEGER PRIMARY KEY,
        item_name TEXT NOT NULL UNIQUE
    );
    """)

    cursor.execute("""
    CREATE TABLE Sales (
        sale_id INTEGER PRIMARY KEY,
        customer_id INTEGER NOT NULL,
        order_id INTEGER NOT NULL,
        FOREIGN KEY(customer_id) REFERENCES Customer(customer_id)
            ON DELETE CASCADE
    );
    """)

    cursor.execute("""
    CREATE TABLE Orders (
        order_id INTEGER NOT NULL,
        item_id INTEGER NOT NULL,
        quantity INTEGER,
        FOREIGN KEY(item_id) REFERENCES Items(item_id)
            ON DELETE CASCADE
    );
    """)

    logging.info("Tables created successfully.")


def insert_sample_data(conn):
    """
    Insert sample data inside a transaction.
    If any error occurs, rollback ensures no partial insert.
    """
    cursor = conn.cursor()

    try:
        # Customers
        cursor.executemany("""
        INSERT INTO Customer (customer_id, age)
        VALUES (?, ?);
        """, [
            (1, 21),
            (2, 23),
            (3, 35),
            (4, 40),
            (5, 28),
            (6, 30),
            (7, 37)
        ])

        # Items
        cursor.executemany("""
        INSERT INTO Items (item_id, item_name)
        VALUES (?, ?);
        """, [
            (1, 'x'),
            (2, 'y'),
            (3, 'z')
        ])

        # Sales
        cursor.executemany("""
        INSERT INTO Sales (sale_id, customer_id, order_id)
        VALUES (?, ?, ?);
        """, [
            (1, 1, 101),
            (2, 1, 102),
            (3, 2, 103),
            (4, 3, 104),
            (5, 3, 105),
            (6, 4, 106),
            (7, 5, 107),
            (8, 6, 108)
        ])

        # Orders
        cursor.executemany("""
        INSERT INTO Orders (order_id, item_id, quantity)
        VALUES (?, ?, ?);
        """, [
            (101, 1, 5),
            (101, 2, None),
            (101, 3, None),

            (102, 1, 5),

            (103, 1, 1),
            (103, 2, 1),
            (103, 3, 1),

            (104, 3, 1),
            (105, 3, 1),
            (106, 1, 1),
            (107, 2, 2),
            (108, 3, 3)
        ])

        conn.commit()
        logging.info("Sample data inserted successfully.")

    except Exception as e:
        conn.rollback()
        logging.error(f"Error inserting sample data: {e}")
        raise


# ==============================
# Main Execution
# ==============================

def main():
    conn = None
    try:
        conn = get_connection()
        drop_tables(conn)
        create_tables(conn)
        insert_sample_data(conn)
        logging.info("Database setup completed successfully.")

    except Exception as e:
        logging.error(f"Database setup failed: {e}")

    finally:
        if conn:
            conn.close()
            logging.info("Database connection closed.")


if __name__ == "__main__":
    main()