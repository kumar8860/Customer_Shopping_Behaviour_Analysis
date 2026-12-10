# Customer Shopping Behaviour Analysis

End-to-end data analytics project using **Python, PostgreSQL and Power BI** to
understand customer spending patterns and support business decisions.

## Objective
Analyse customer transactions to find which categories, customer segments and
purchasing behaviours drive revenue.

## Dataset
- 3,900 customer transactions, 19 columns
- Fields: age, gender, item purchased, category, purchase amount, location,
  size, colour, season, review rating, subscription status, shipping type,
  discount applied, previous purchases, payment method, purchase frequency

## Tools Used
| Stage | Tools |
|---|---|
| Data cleaning and feature engineering | Python (pandas) |
| Database and analysis | PostgreSQL, SQLAlchemy |
| Dashboard | Power BI |

## Project Workflow
1. **Python**: loaded the raw data, checked missing values and duplicates,
   standardised column names, merged equivalent labels, saved the cleaned file.
2. **SQL**: loaded the cleaned data into PostgreSQL and answered business
   questions with queries (see `sql_queries.sql`).
3. **Power BI**: built an interactive dashboard of the key findings.

## Key Insights
- [Your finding 1, e.g. which category earns the most revenue]
- [Your finding 2, e.g. subscribers vs non-subscribers spending]
- [Your finding 3, e.g. top states or age group]
- [Your finding 4, e.g. discount impact]

## Dashboard
![Dashboard](dashboard/dashboard.png)

## Project Structure
├── raw_data/ original dataset
├── cleaned_data/ cleaned dataset
├── dashboard/ Power BI file and screenshots
├── reports/ charts and outputs
├── clean_data.py data cleaning
├── load_to_sql.py loads data into PostgreSQL
├── test_connection.py tests the database connection
├── sql_queries.sql SQL analysis queries
├── db_config_example.py database settings template
└── requirements.txt Python dependencies


## How to Run
1. `pip install -r requirements.txt`
2. Copy `db_config_example.py` to `db_config.py` and enter your PostgreSQL password
3. `python clean_data.py`
4. Create a database named `customer_behaviour` in PostgreSQL
5. `python load_to_sql.py`
6. Run the queries in `sql_queries.sql`
7. Open the Power BI file in `dashboard/`
