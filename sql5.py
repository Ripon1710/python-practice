import sqlite3

conn = sqlite3.connect("shop.db")
cur = conn.cursor()

cur.execute ("DELETE FROM items WHERE name = 'ramen'")
conn.commit()

cur.execute ("SELECT * FROM items")
rows = cur.fetchall()
for row in rows:
    print(row)