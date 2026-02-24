from pydantic import BaseModel,Field
from typing import List,Dict,Optional

# TODO : Create Employee model
# Fields :
# - id : int
# - name : str(min 3 chars)
# - department : optional str (default 'General' )
# - salary: float (must be >= 10000)

class Employee(BaseModel):
    id:int
    name:str=Field(
        ...,
        min_length=3,
        max_length=50,
        description="Employee Name",
        examples="Fill like the Jonny"
    )
    department : Optional[str]=None
    salary:float=Field(
        ...,
        ge=10000
    )

emp_dict = {
    'id':1,
    'name': 'Numan',
    'department': 'IT',
    'salary' : 11110
}

emp = Employee(**emp_dict)
print(emp.model_dump_json(indent=2))