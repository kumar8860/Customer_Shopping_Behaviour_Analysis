from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent
RAW_FILE = BASE_DIR / "raw_data" / "shopping_data.csv"
CLEAN_DIR = BASE_DIR / "cleaned_data"
CLEAN_FILE = CLEAN_DIR / "customer_shopping_cleaned.csv"
CLEAN_DIR.mkdir(exist_ok=True)

# Load (raw file is tab-separated)
df = pd.read_csv(RAW_FILE, sep="\t")
print("Loaded:", df.shape)

# Standardise column names
df.columns = df.columns.str.lower().str.strip().str.replace(" ", "_")

# Checks
print("Missing values:", df.isnull().sum().sum())
print("Duplicate rows:", df.duplicated().sum())

# Trim spaces in text columns
for col in df.select_dtypes(include="str").columns:
    df[col] = df[col].str.strip()

# Merge labels that mean the same thing
df["frequency_of_purchases"] = df["frequency_of_purchases"].replace({
    "Bi-Weekly": "Fortnightly",
    "Every 3 Months": "Quarterly",
})

# Save
df.to_csv(CLEAN_FILE, index=False)
print("Saved:", CLEAN_FILE, df.shape)