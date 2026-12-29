import sqlite3
conn = sqlite3.connect("shop.db")
cur = conn.cursor()

cur.execute ("CREATE TABLE IF NOT EXISTS products (id INTEGER PRIMARY KEY, name TEXT, price INTEGER)")

cur.execute ("INSERT INTO products(name, price) VALUES('coffee', 150)")
cur.execute ("INSERT INTO products(name, price) VALUES('tea', 100)")
cur.execute ("INSERT INTO products(name, price) VALUES('biryani', 800)")

conn.commit()

cur.execute ("SELECT * FROM products")
rows = cur.fetchall()
for row in rows:
    print(row)