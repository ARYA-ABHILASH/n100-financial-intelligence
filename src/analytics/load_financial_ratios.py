import sqlite3
from pathlib import Path
import pandas as pd

DB = Path("db/nifty100.db")
INPUT = Path("output/analytics/financial_analytics.csv")

print("=" * 70)
print("Loading Financial Ratios into SQLite")
print("=" * 70)

df = pd.read_csv(INPUT)

conn = sqlite3.connect(DB)

df.to_sql(
    "financial_ratios",
    conn,
    if_exists="replace",
    index=False
)

count = conn.execute(
    "SELECT COUNT(*) FROM financial_ratios"
).fetchone()[0]

conn.close()

print(f"Rows inserted : {count}")
print("=" * 70)