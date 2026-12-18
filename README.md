# SQL & Python Data Pipeline

A small, beginner-friendly data pipeline that turns messy sales data into a clean SQLite database and answers business questions with SQL.

## What this project does

1. **Reads** a raw sales file (`data/raw_sales.csv`) that contains typical real-world problems: missing values and duplicate rows.
2. **Cleans** the data with `pandas`.
3. **Saves** the clean data into a SQLite database (`sales.db`).
4. **Analyses** the data with SQL queries (top products, monthly revenue, sales by country and city).

```
raw_sales.csv  -->  pipeline.py (clean)  -->  sales.db  -->  queries.sql (analyse)
```

## Project structure

| File | Purpose |
|---|---|
| `data/raw_sales.csv` | Small synthetic dataset (43 rows) with intentional missing values and duplicates. |
| `pipeline.py` | Reads the CSV, cleans it with pandas, and writes it to the `sales` table in `sales.db`. |
| `queries.sql` | Four SQL queries that analyse the `sales` table. |
| `requirements.txt` | Python packages needed to run the project. |
| `sales.db` | SQLite database. Created automatically when you run `pipeline.py`. |

## How to run

You need Python 3.9 or newer.

```bash
# 1. Clone the repository
git clone https://github.com/apolloshyy/sql-python-data-pipeline.git
cd sql-python-data-pipeline

# 2. Install the requirement
pip install -r requirements.txt

# 3. Run the pipeline
python pipeline.py

# 4. Run the SQL queries (requires the sqlite3 command-line tool)
sqlite3 -header -column sales.db < queries.sql
```

If you do not have the `sqlite3` command-line tool, you can open `sales.db` with a free program such as [DB Browser for SQLite](https://sqlitebrowser.org/) and paste the queries from `queries.sql`.

## Data cleaning steps

| Problem in the raw data | What the pipeline does |
|---|---|
| Duplicate rows (3) | Removes exact duplicates. |
| Missing `quantity` or `unit_price` (2 rows) | Removes these rows, because revenue cannot be calculated without them. |
| Missing `customer_name` or `city` | Keeps the row and fills the gap with `"Unknown"`. |
| Dates stored as plain text | Converts them to a standard `YYYY-MM-DD` format. |
| No revenue column | Adds `revenue = quantity x unit_price`. |

Console output when running `python pipeline.py`:

```
Read 43 rows from raw_sales.csv
Removed 3 duplicate rows
Removed 2 rows with missing quantity or price
Clean data has 38 rows
Saved the data to table 'sales' in sales.db
Done!
```

## SQL queries

| # | Question | Main SQL ideas used |
|---|---|---|
| 1 | Which are the top 5 products by items sold? | `GROUP BY`, `SUM`, `ORDER BY`, `LIMIT` |
| 2 | How much revenue do we earn each month? | `strftime`, `GROUP BY` |
| 3 | How do sales differ by country? | `COUNT`, `SUM`, `GROUP BY` |
| 4 | How do sales differ by country and city? | `GROUP BY` with two columns |

## Tools used

- Python (`pandas`, `sqlite3`, `pathlib`)
- SQL (SQLite)

## What I learned

- How to build a simple ETL process: Extract, Transform, Load.
- How to find and fix common data quality problems.
- How to connect Python and SQL in one workflow.

## Possible next steps

- Add automated tests for the cleaning step.
- Add charts of the SQL results (for example with `matplotlib`).
- Replace SQLite with PostgreSQL.

## Author

Built by [apolloshyy](https://github.com/apolloshyy) as part of my Data Science portfolio.
