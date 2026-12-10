from pathlib import Path
import pandas as pd
from sqlalchemy import create_engine, text
from db_config import CONNECTION_URL

TABLE_NAME = "customer"
BASE_DIR = Path(__file__).resolve().parent
CSV_FILE = BASE_DIR / "cleaned_data" / "customer_shopping_cleaned.csv"

if not CSV_FILE.exists():
    raise SystemExit(f"File not found: {CSV_FILE}\nRun clean_data.py first.")

df = pd.read_csv(CSV_FILE)
print("Rows read from CSV:", len(df))

engine = create_engine(CONNECTION_URL)
df.to_sql(TABLE_NAME, engine, if_exists="replace", index=False)

with engine.connect() as conn:
    count = conn.execute(text(f"SELECT COUNT(*) FROM {TABLE_NAME};")).scalar()
print(f"Table '{TABLE_NAME}' now has {count} rows")