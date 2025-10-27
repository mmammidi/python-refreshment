from repository import ItemRepository
from models import Item

class ItemService:
    def __init__(self, repository: ItemRepository):
        self.repository = repository
    
    def create_item(self, id: int, name: str, price: float, in_stock:bool = True):
        item = Item(id= id, name= name, price = price, in_stock = in_stock)
        return self.repository.create_item(item)
    
    def get_item(self, itemId: int):
        return self.repository.get(itemId)
        
    def list_items(self):
        return self.repository.list()
    
    def delete_item(self, itemId: int):
        return self.repository.delete(itemId)
    