from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session

from database import Base, engine, get_db
from models import Item
from schemas import ItemCreate, ItemRead
from repository import ItemRepository
from services import ItemService

Base.metadata.create_all(bind=engine)

app = FastAPI()

def get_item_service(db: Session = Depends(get_db)):
    repo = ItemRepository(db)
    service = ItemService(repo)
    return service

#create item
@app.post("/items/", response_model=ItemRead)
def create_item(item: ItemCreate, service: ItemService = Depends(get_item_service)):
    return service.create_item(item.id, item.name, item.price, item.in_stock)

#get item by id
@app.get("/items/{item_id}", response_model=ItemRead)
def get_item(item_id:int, itemService: ItemService = Depends(get_item_service)):
    return itemService.get_item(item_id)

@app.get("/items/", response_model=list[ItemRead])
def list_items(itemService: ItemService = Depends(get_item_service)):
    return itemService.list_items()


@app.delete("/items/{itemId}")
def delete_item(itemId: int, itemService: ItemService = Depends(get_item_service)):
    deleted_item = itemService.delete_item(itemId)
    if deleted_item:
        return {"Message" : "Item deleted"}
    return {"error": "Items not found"}
