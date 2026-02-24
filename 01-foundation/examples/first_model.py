from pydantic import BaseModel 


class User(BaseModel):
    id:int
    name:str
    is_active : bool


input_data = {
    'id' : 101, 
    'name' : 'chaicode',
    'is_active' : True,
    'bool' : False
}

user = User(**input_data)
import sys
print(user)
print(user.model_fields)
print(user.model_json_schema)
print(user.model_dump(),type(user.model_dump()))
print(sys.getsizeof(user))
print(type(user)) 