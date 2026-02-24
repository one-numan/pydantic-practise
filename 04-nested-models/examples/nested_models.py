from typing import List , Optional
from pydantic import BaseModel


class Address(BaseModel):
    street: str
    city : str
    postal_code: str


class User(BaseModel):
    id : int
    name : str
    address : Address
     

class Comment(BaseModel): # Forward Referencing | Self Reference Class
    id: int
    content: str
    replies: Optional[List['Comment']] = None #  Forward Referencing | 

Comment.model_rebuild() # Required its ForWard Referencing

address= Address(
    street= 'Gali No.2',
    city= 'Noida',
    postal_code='201313'
)

user =  User(
    id=1,
    name="John",
    address=address
)


comment = Comment(
    id=1,
    content="First Comment",
    replies=[
        Comment(id=2,content='Replie1'),

        Comment(id=3,content='Replie2'),

        Comment(id=4,content='Replie3'),

        Comment(id=5,content='Replie4')
    ]
)

print(user,comment,address)