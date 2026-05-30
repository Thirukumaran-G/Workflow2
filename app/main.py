from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List, Optional

app = FastAPI(
    title="DevOps Practice API",
    version="1.0.0",
    description="FastAPI app to practice GitHub Actions DevOps workflows"
)

# In-memory store
items = {}

class Item(BaseModel):
    name: str
    price: float
    in_stock: bool = True
    description: Optional[str] = None

@app.get("/")
def root():
    return {"message": "FastAPI DevOps Practice", "status": "healthy"}

@app.get("/health")
def health_check():
    return {"status": "ok", "version": "1.0.0"}

@app.get("/items", response_model=List[dict])
def get_items():
    return [{"id": k, **v} for k, v in items.items()]

@app.get("/items/{item_id}")
def get_item(item_id: int):
    if item_id not in items:
        raise HTTPException(status_code=404, detail="Item not found")
    return {"id": item_id, **items[item_id]}

@app.post("/items/{item_id}", status_code=201)
def create_item(item_id: int, item: Item):
    items[item_id] = item.dict()
    return {"message": "created", "id": item_id}

@app.put("/items/{item_id}")
def update_item(item_id: int, item: Item):
    if item_id not in items:
        raise HTTPException(status_code=404, detail="Item not found")
    items[item_id] = item.dict()
    return {"message": "updated", "id": item_id}

@app.delete("/items/{item_id}")
def delete_item(item_id: int):
    if item_id not in items:
        raise HTTPException(status_code=404, detail="Item not found")
    del items[item_id]
    return {"message": "deleted"}