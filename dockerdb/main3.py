import os
import psycopg
from psycopg.rows import dict_row
from fastapi import FastAPI, HTTPException
from dotenv import load_dotenv

load_dotenv()

app = FastAPI()

conn_str = f"host={os.getenv('DB_HOST', 'localhost')} dbname=shopdb user=postgres password={os.getenv('DB_PASSWORD')}"

@app.get("/items")
def get_items():
    conn = psycopg.connect(conn_str, row_factory=dict_row)
    cur = conn.cursor()
    cur.execute("SELECT id, name, price FROM products ORDER BY id")
    rows = cur.fetchall()
    conn.close()
    return rows

@app.get("/items/{item_id}")
def get_item(item_id: int):
    conn = psycopg.connect(conn_str, row_factory=dict_row)
    cur = conn.cursor()
    cur.execute("SELECT id, name, price FROM products WHERE id = %s", (item_id,))
    row = cur.fetchone()
    conn.close()
    if row is None:
        raise HTTPException(status_code=404, detail="Item not found")
    return row

@app.post("/items", status_code=201)
def add_item(item: dict):
    conn = psycopg.connect(conn_str, row_factory=dict_row)
    cur = conn.cursor()
    cur.execute("INSERT INTO products (name, price) VALUES(%s, %s) RETURNING id", (item["name"], item["price"]))
    new_id = cur.fetchone()["id"]
    conn.commit()
    conn.close()
    return {"id": new_id, "name": item["name"], "price": item["price"]}
