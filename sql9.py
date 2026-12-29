import sqlite3

conn = sqlite3.connect("shop.db")
cur = conn.cursor()

cur.execute ("DELETE FROM products WHERE id = 5")
conn.commit()

cur.execute ("SELECT * FROM products")
rows = cur.fetchall()
for row in rows:
    print(row)