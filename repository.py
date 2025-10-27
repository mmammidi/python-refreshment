from sqlalchemy.orm import Session
from models import Item


class ItemRepository:
    def __init__(self, db: Session):
        self.db = db


    def create_item(self, item: Item):
        self.db.add(item)
        self.db.commit()
        self.db.refresh(item)
        return item

    def get(self, item_id: int):
        return self.db.query(Item).filter(Item.id == item_id).first()

    def list(self):
        return self.db.query(Item).all()

    def delete(self, item_id:int):
        item = self.get(item_id)
        if item:
            self.db.delete(item)
            self.db.commit()
        return item









