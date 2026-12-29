import sqlite3

conn = sqlite3.connect("shop.db")
cur = conn.cursor()

cur.execute ("INSERT INTO products(name, price) VALUES ('coffee', 180)")
conn.commit()

cur.execute ("SELECT * FROM products")
rows = cur.fetchall()
for row in rows:
    print(row)

cur.execute ("DELETE FROM products WHERE id = 4")
conn.commit()
cur.execute ("SELECT * FROM products")
rows = cur.fetchall()
for row in rows:
    print(row)