import os
import csv
import psycopg
from dotenv import load_dotenv

load_dotenv()

conn = psycopg.connect(f"host=localhost dbname=shopdb user=postgres password={os.getenv('DB_PASSWORD')}")
cur = conn.cursor()

cur.execute("SELECT job_id, title, wage, place, url FROM jobs ORDER BY title ")
rows = cur.fetchall()

with open("jobs.csv", "w", newline="", encoding="utf-8-sig") as f:
    writer = csv.writer(f)
    writer.writerow(["job_id", "title", "wage", "place", "url"])
    for row in rows:
        writer.writerow(row)

print(len(rows), "jobs written to jobs.csv")
conn.close()