import os
import psycopg
from dotenv import load_dotenv

load_dotenv()

conn_str = f"host=localhost dbname=shopdb user=postgres password={os.getenv('DB_PASSWORD')}"
conn = psycopg.connect(conn_str)
cur = conn.cursor()

cur.execute ("CREATE TABLE IF NOT EXISTS students (id SERIAL PRIMARY KEY, name TEXT, score INTEGER)")
cur.execute ("INSERT INTO students (name, score) VALUES(%s, %s)", ("Ripon", 90))
cur.execute ("INSERT INTO students (name, score) VALUES(%s, %s)",("Showrov", 65))
cur.execute ("INSERT INTO students (name, score) VALUES(%s, %s)",("Sujan", 95))
conn.commit()

cur.execute ("SELECT * FROM students ORDER BY score DESC")
rows = cur.fetchall()
for row in rows:
    print(row)

cur.execute("SELECT * FROM students WHERE score >= %s", (70,))
rows = cur.fetchall()
for row in rows:
    print(row)