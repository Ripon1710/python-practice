import sqlite3

conn = sqlite3.connect("shop.db")
cur = conn.cursor()

cur.execute ("UPDATE items SET price = 120 WHERE name = 'tea'")
conn.commit()

cur.execute ("SELECT * FROM items")
rows = cur.fetchall()
for row in rows:
    print(row)