from pydantic import BaseModel, ConfigDict
from typing import List
from datetime import datetime

class Address(BaseModel):
    street:str
    city:str
    zip_code:str


class User(BaseModel):
    id:int
    name:str
    email:str
    is_active:bool=True
    createdAt:datetime
    tags:List[str]=[]
    address:Address

    model_config = ConfigDict(
        json_encoders = {
            datetime : lambda v:v.strftime('%d-%m-%Y %H:%M:%S'), 
        }
    )

# Creating a user Interface
user = User(
    id=1,
    name="Numan",
    email="numan@onenuman.com",
    createdAt=datetime(2024,3,15,14,30),
    address=Address(
        street="Rasoolpur Navada",
        city="Noida",
        zip_code="201309",
    ),
    is_active=True,
    tags=["Premium","Subscriber"]
)
 

print(user)
python_dict = user.model_dump()
python_json = user.model_dump_json()
print(python_dict)
print(python_json)