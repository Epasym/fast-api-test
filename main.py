from fastapi import FastAPI, Response, status
from pydantic import BaseModel

app = FastAPI()

items = {}

class Item(BaseModel):
    name: str
    price: float
    is_offer: bool | None = None

@app.get("/")
def read_root():
    return {"Hello": "World"}


@app.get("/items/{item_id}")
def read_item(item_id: int, response: Response):
    if item_id in items:
        return items[item_id]
    response.status_code = status.HTTP_404_NOT_FOUND
    return None

@app.put("/items/{item_id}")
def update_item(item_id: int, item: Item):
    items[item_id] = item
    return {"item_name": item.name, "item_id": item_id}
