import sqlite3
import logging
import csv
from pathlib import Path
from contextlib import contextmanager
from typing import List, Tuple

DB_NAME = "database.sqlite"
OUTPUT_DIR = Path("output")

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s"
)

@contextmanager
def get_connection():
    conn = None
    try:
        conn = sqlite3.connect(DB_NAME)
        conn.execute("PRAGMA foreign_keys = ON;")
        logging.info("Database connection established.")
        yield conn
    except sqlite3.Error as e:
        logging.error(f"Database error: {e}")
        raise
    finally:
        if conn:
            conn.close()
            logging.info("Database connection closed.")


def write_csv(data: List[Tuple], filename: str):
    OUTPUT_DIR.mkdir(exist_ok=True)
    file_path = OUTPUT_DIR / filename

    try:
        with open(file_path, mode="w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f, delimiter=";")
            writer.writerow(["Customer", "Age", "Item", "Quantity"])
            writer.writerows(data)

        logging.info(f"CSV written successfully → {file_path}")
    except Exception as e:
        logging.error(f"CSV writing failed: {e}")
        raise