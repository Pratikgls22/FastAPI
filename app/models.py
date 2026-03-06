from pydantic import BaseModel

class Products(BaseModel):
    id: int
    name: str
    price: float
    description: str
    quantity: int



    # When use BaseModel then no need to use constructor
    # def __init__(self, id: int , name: str, price: int , description: str, quantity: int):
    #     self.id = id
    #     self.name = name
    #     self.price = price
    #     self.description = description
    #     self.quantity = quantity
