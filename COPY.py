import sqlite3
conn = sqlite3.connect("itstep_DB.sl3", 5)
cur = conn.cursor()
cur.execute("SELECT name FROM sqlite_master WHERE type='table';")
tables = cur.fetchall()
print("Таблиці в базі даних:")
for table in tables:
    print(table[0])
for table in tables:
    cur.execute(f"SELECT * FROM {table[0]}")
    rows = cur.fetchall()
    print(f"\nЗаписи з таблиці {table[0]}:")
    for row in rows:
        print(row)

conn.close()
