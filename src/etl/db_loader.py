import sqlite3
import pandas as pd
from pathlib import Path

DB_FILE = "db/nifty100.db"
DATA_FOLDER = Path("data/processed")

conn = sqlite3.connect(DB_FILE)

print("=" * 60)
print("Loading CSV files into SQLite")
print("=" * 60)

for csv_file in DATA_FOLDER.glob("*.csv"):

    table_name = csv_file.stem

    try:
        df = pd.read_csv(csv_file)

        df.to_sql(
            table_name,
            conn,
            if_exists="replace",
            index=False
        )

        print(f"✓ {table_name:<25} {len(df)} rows loaded")

    except Exception as e:

        print(f"✗ {table_name}: {e}")

conn.close()

print("=" * 60)
print("Database Created Successfully")
print("=" * 60)
