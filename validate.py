from typing import List, Tuple

EXPECTED_COLUMNS = 4


def normalize(data: List[Tuple]) -> List[Tuple]:
    return sorted([tuple(row) for row in data])


def validate_structure(data: List[Tuple]):
    for row in data:
        if len(row) != EXPECTED_COLUMNS:
            raise ValueError("Invalid result structure.")


def validate_business_rules(data: List[Tuple]):
    for customer, age, item, quantity in data:
        if quantity < 0:
            raise ValueError("Negative quantity detected.")
        if not (18 <= age <= 35):
            raise ValueError("Invalid age range detected.")


def validate_results_identical(sql_result, pandas_result):
    validate_structure(sql_result)
    validate_structure(pandas_result)

    validate_business_rules(sql_result)
    validate_business_rules(pandas_result)

    if normalize(sql_result) != normalize(pandas_result):
        raise ValueError("SQL and Pandas results are NOT identical.")