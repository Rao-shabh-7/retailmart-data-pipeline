import sqlite3
import pandas as pd

conn = sqlite3.connect("database/retailmart.db")
cur = conn.cursor()
cur.execute("SELECT name FROM sqlite_master WHERE type='table';")
tables = [r[0] for r in cur.fetchall()]
print("TABLES:", tables)
for t in tables:
    print(f"\n-- {t}")
    try:
        df = pd.read_sql_query(f"SELECT * FROM \"{t}\" LIMIT 5;", conn)
    except Exception as e:
        print("Error reading table:", e)
        continue
    if df.empty:
        print("(no rows)")
    else:
        print(df.to_string(index=False))
conn.close()
