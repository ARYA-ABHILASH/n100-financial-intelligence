import sqlite3
import os

db_path = "db/nifty100.db"

print("Opening:", os.path.abspath(db_path))

conn = sqlite3.connect(db_path)
cursor = conn.cursor()

cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
tables = cursor.fetchall()

print("Tables:", tables)

if any(t[0] == "companies" for t in tables):
    cursor.execute("SELECT COUNT(*) FROM companies")
    print("Companies:", cursor.fetchone()[0])
else:
    print("companies table not found!")

conn.close()
