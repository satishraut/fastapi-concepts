from pydantic import BaseModel
from fastapi import FastAPI, status, HTTPException

app = FastAPI()

# Response model is used for defining the structure of the 
# response data that will be sent back to the client. 
# It helps in validating and documenting the response format.

class UserResponseModel(BaseModel):
    name: str
    age: int

@app.get("/user", response_model=UserResponseModel)
async def get_user():
    return {
        "name": "John Doe",
        "age": 30
    }

@app.post("/create_user", status_code=status.HTTP_201_CREATED)
def create_user():
    return {"message": "User created successfully"}

@app.get("/user_get/{user_id}")
def get_user_by_id(user_id: int):
    if user_id == 1:
        return {"status": "Success",
                "user": {
                    "name": "John Doe",
                    "age": 30
                },
                "message": "User retrieved successfully"}
    else:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")