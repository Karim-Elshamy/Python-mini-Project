import sqlite3

conn = sqlite3.connect("tasks.db")
cur = conn.cursor()

cur.execute("SELECT id, name, command, status FROM tasks")
rows = cur.fetchall()

for row in rows:
    print(row)

conn.close()