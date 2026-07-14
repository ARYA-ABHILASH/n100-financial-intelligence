import sqlite3
import pandas as pd
from pathlib import Path

DB = "db/nifty100.db"
OUTPUT = Path("output")
OUTPUT.mkdir(exist_ok=True)

conn = sqlite3.connect(DB)

tables = pd.read_sql_query(
    "SELECT name FROM sqlite_master WHERE type='table';",
    conn
)

audit = []

for table in tables["name"]:

    rows = pd.read_sql_query(
        f"SELECT COUNT(*) as total FROM {table}",
        conn
    ).iloc[0]["total"]

    audit.append({
        "table_name": table,
        "rows_loaded": rows,
        "status": "SUCCESS"
    })

audit = pd.DataFrame(audit)

audit.to_csv(
    OUTPUT / "load_audit.csv",
    index=False
)

print(audit)

conn.close()