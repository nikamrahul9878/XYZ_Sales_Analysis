import pandas as pd
from utils import get_connection, write_csv


def fetch_data(conn):
    cursor = conn.cursor()

    customer = pd.DataFrame(cursor.execute("SELECT * FROM Customer").fetchall(),
                            columns=["customer_id", "age"])

    sales = pd.DataFrame(cursor.execute("SELECT * FROM Sales").fetchall(),
                         columns=["sale_id", "customer_id", "order_id"])

    orders = pd.DataFrame(cursor.execute("SELECT * FROM Orders").fetchall(),
                          columns=["order_id", "item_id", "quantity"])

    items = pd.DataFrame(cursor.execute("SELECT * FROM Items").fetchall(),
                         columns=["item_id", "item_name"])

    return customer, sales, orders, items


def process_data(customer, sales, orders, items):
    df = customer.merge(sales, on="customer_id") \
                 .merge(orders, on="order_id") \
                 .merge(items, on="item_id")

    df = df[df["age"].between(18, 35)]
    df = df[df["quantity"].notna()]

    result = df.groupby(
        ["customer_id", "age", "item_name"]
    )["quantity"].sum().reset_index()

    result = result[result["quantity"] > 0]
    result = result.sort_values(["customer_id", "item_name"])

    return result.values.tolist()


def main():
    with get_connection() as conn:
        customer, sales, orders, items = fetch_data(conn)
        result = process_data(customer, sales, orders, items)
        write_csv(result, "pandas_result.csv")


if __name__ == "__main__":
    main()
