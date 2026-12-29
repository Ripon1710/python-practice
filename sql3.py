import sqlite3

conn = sqlite3.connect("shop.db")
cur = conn.cursor()

cur.execute("SELECT * FROM items ORDER BY PRICE DESC")
rows = cur.fetchall()
for row in rows:
    print(row)