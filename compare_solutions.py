from utils import get_connection
from sql_solution import run_query
from pandas_solution import fetch_data, process_data
from validate import validate_results_identical


def main():
    with get_connection() as conn:

        sql_result = run_query(conn)

        customer, sales, orders, items = fetch_data(conn)
        pandas_result = process_data(customer, sales, orders, items)

        validate_results_identical(sql_result, pandas_result)

    print("SUCCESS: SQL and Pandas results are identical.")


if __name__ == "__main__":
    main()