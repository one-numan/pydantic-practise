from pydantic import BaseModel,Field , computed_field 

# TODO : Create Booking Model
# Fields :
# - user_id : int
# - room_id : int
# - nights : int (must be >= 1 )
# - rate_per_night: float
# Also, Add computed fiield : total_amount = nights * rate_per_night

class Booking(BaseModel):
    id : int
    user_id : int
    room_id : int
    nights : int = Field(...,ge=1)
    rate_per_night: float

    @computed_field 
    @property
    def total_amount(self) -> float :
        return self.nights * self.rate_per_night
    

print(Booking(id=12,user_id=122,room_id=1111111111123,nights=1111111111,rate_per_night=213).model_dump_json(indent=2))
