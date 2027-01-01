from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message" "Heello, Ripon"}

@app.get("/items")
def get_items():
    return [{"name": "coffee", "price": 150}, {"name": "tea", "price": 100}]

