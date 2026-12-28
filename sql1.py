import sqlite3

conn = sqlite3.connect("shop.db")
cur = conn.cursor()

cur.execute("CREATE TABLE IF NOT EXISTS items (name TEXT, price INTEGER)")

cur.execute("INSERT INTO items VALUES ('coffee', 150)")
cur.execute("INSERT INTO items VALUES ('tea', 100)")
cur.execute("INSERT INTO items VALUES ('biryani', 800)")
cur.execute("INSERT INTO items VALUES ('ramen', 900)")

conn.commit()

cur.execute("SELECT * FROM items")
rows = cur.fetchall()
for row in rows:
    print(row)