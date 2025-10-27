from pydantic import BaseModel

class ItemCreate(BaseModel):
    id: int
    name: str
    price:float
    in_stock:bool = True

class ItemRead(ItemCreate):
    pass


class config:
    org_mode = True


