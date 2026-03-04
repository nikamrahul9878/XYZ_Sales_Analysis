from utils import get_connection, write_csv

QUERY = """
SELECT 
    c.customer_id,
    c.age,
    i.item_name,
    CAST(SUM(o.quantity) AS INTEGER)
FROM Customer c
JOIN Sales s ON c.customer_id = s.customer_id
JOIN Orders o ON s.order_id = o.order_id
JOIN Items i ON o.item_id = i.item_id
WHERE c.age BETWEEN 18 AND 35
  AND o.quantity IS NOT NULL
GROUP BY c.customer_id, c.age, i.item_name
HAVING SUM(o.quantity) > 0
ORDER BY c.customer_id, i.item_name;
"""


def run_query(conn):
    cursor = conn.cursor()
    cursor.execute(QUERY)
    return cursor.fetchall()


def main():
    with get_connection() as conn:
        result = run_query(conn)
        write_csv(result, "sql_result.csv")


if __name__ == "__main__":
    main()