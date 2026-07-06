from pydantic import BaseModel
from fastapi import FastAPI, HTTPException
from fastapi.responses import JSONResponse

app = FastAPI()

class UserNotFoundException(HTTPException):
    def __init__(self, user_id: int):
        super().__init__(status_code=404, detail=f"User with ID {user_id} not found")

@app.exception_handler(UserNotFoundException)
async def user_not_found_exception_handler(request, exc: UserNotFoundException):
    return JSONResponse(
        status_code=exc.status_code,
        content={"message": exc.detail,
                 },
    )

@app.get("/user/{name}")
def get_user_by_name(name: str):
    if name != "Satish Raut":
        raise UserNotFoundException(user_id=0)  # Using 0 as a placeholder for user_id
    return {"name": name, "age": 30, "email": "satish.raut@example.com"}

@app.get("/users/{user_id}")
def get_user(user_id: int):
    if user_id != 1:
        raise HTTPException(status_code=404, detail="User not found")
    return {"user_id": user_id, "name": "Satish Raut"}
