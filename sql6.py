import sqlite3

conn = sqlite3.connect("shop.db")
cur = conn.cursor()

cur.execute("SELECT name, price FROM items")
rows = cur.fetchall()
for row in rows:
    print(row)