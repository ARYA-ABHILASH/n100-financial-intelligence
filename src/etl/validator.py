import sqlite3
import pandas as pd
from pathlib import Path

DB = "db/nifty100.db"
OUTPUT = Path("output")
OUTPUT.mkdir(exist_ok=True)

conn = sqlite3.connect(DB)

issues = []

tables = pd.read_sql_query(
    "SELECT name FROM sqlite_master WHERE type='table';",
    conn
)["name"].tolist()

print("=" * 60)
print("Running Data Quality Validation")
print("=" * 60)

for table in tables:

    df = pd.read_sql_query(f"SELECT * FROM {table}", conn)

    # DQ-01: Empty table
    if len(df) == 0:
        issues.append({
            "rule": "DQ-01",
            "severity": "CRITICAL",
            "table": table,
            "message": "Table contains no rows"
        })

    # DQ-02: Duplicate rows
    duplicates = df.duplicated().sum()

    if duplicates > 0:
        issues.append({
            "rule": "DQ-02",
            "severity": "WARNING",
            "table": table,
            "message": f"{duplicates} duplicate rows found"
        })

    # DQ-03: Missing values
    missing = df.isnull().sum().sum()

    if missing > 0:
        issues.append({
            "rule": "DQ-03",
            "severity": "WARNING",
            "table": table,
            "message": f"{missing} missing values found"
        })

    print(f"✓ {table}")

conn.close()

report = pd.DataFrame(issues)

if report.empty:
    report = pd.DataFrame([{
        "rule": "None",
        "severity": "None",
        "table": "None",
        "message": "No validation failures"
    }])

report.to_csv(
    OUTPUT / "validation_failures.csv",
    index=False
)

print("\nValidation Complete")
print(report)