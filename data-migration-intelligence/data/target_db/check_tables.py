import sqlite3

conn = sqlite3.connect("target.db")
cursor = conn.cursor()

tables = cursor.execute(
    "SELECT name FROM sqlite_master WHERE type='table'"
).fetchall()

print(tables)

conn.close()
