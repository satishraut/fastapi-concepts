from pydantic import BaseModel
from fastapi import FastAPI

app = FastAPI()
# pydantic is a data validation and settings management library that uses Python type annotations. 
# It allows you to define data models with type hints, and it automatically validates the data against those models.
class Address(BaseModel):
    city: str
    state: str
    zip_code: str

class User(BaseModel):
    id: int
    name: str
    email: str
    address: Address

@app.post("/create_user")
def create_user(user: User):
    return user

