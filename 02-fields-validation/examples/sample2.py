from pydantic import BaseModel,Field
from typing import List,Dict,Optional

# TODO : Create Employee model
# Fields :
# - id : int
# - name : str(min 3 chars)
# - department : optional str (default 'General' )
# - salary: float (must be >= 10000)

class Cart(BaseModel):
    user_id : int
    items : list[str]
    quantites : Dict[str,int]

class BlogPost(BaseModel):
    title : str
    content : str
    image_url : Optional[str]=None
    