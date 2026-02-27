from fastapi import FastAPI, Depends
from pydantic import BaseModel, EmailStr 

app = FastAPI()

class UserSignUp(BaseModel):
    username:str
    email:EmailStr
    password:str

class Settings(BaseModel):
    app_name : str = "Chai APP"
    admin_email : str = 'admin@onenuman.com'


def get_settings():
    return Settings()

@app.post('/signup')
def signup(user:UserSignUp):
    return  {
        "message": f"User {user.Username} Singup"
    }

@app.get('/settings')
def  get_setting_endpoint(settings:Settings = Depends(get_settings)):
    return settings