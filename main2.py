from fastapi import FastAPI, HTTPException

app = FastAPI()
items =[ 
    {"id": 1, "name": "coffee", "price": 150},
    {"id": 2, "name": "tea", "price": 100},
    {"id": 3, "name": "biryani", "price": 800},
    ]

@app.get("/items")
def get_items():
    return items

@app.get("/items/{item_id}")
def get_item(item_id: int):
    for item in items:
        if item["id"] == item_id:
            return item

    raise HTTPException(status_code=404, detail="Item not found")

@app.post("/items", status_code=201)
def add_item(item: dict):
    items.append(item)
    return item

