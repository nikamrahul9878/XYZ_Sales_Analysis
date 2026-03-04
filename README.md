# XYZ Sales Analysis

## Objective
Extract total quantities of each item bought per customer aged 18–35.

## Business Rules
- A sales receipt can have multiple items.
- NULL quantity means not purchased.
- Omit items where total quantity = 0.
- No decimal values.
- CSV delimiter must be ';'.

## Setup

1. Install dependencies:
   pip install -r requirements.txt

2. Create database:
   python setup_database.py

3. Run SQL solution:
   python sql_solution.py

4. Run Pandas solution:
   python pandas_solution.py

Outputs are stored in output/ folder.