from email import header

from pydantic import BaseModel
from fastapi import FastAPI, Depends, Header, HTTPException, status

# what is depend? 
# It is a function that allows you to declare dependencies for your path operation
# functions. It can be used to inject dependencies into your endpoints, 
# such as database connections, authentication, or any other shared resources.

app = FastAPI()

def verity_token(x_token: str = Header(...)):
    if x_token != "mysecrettoken":
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid token")
    return {"message": "Token is valid"}

@app.get("/secure-endpoint")
def secure_endpoint(token: dict = Depends(verity_token)):
    return {"message": "This is a secure endpoint that requires a valid token."}
# def comman_logic():
#     return {"message": "This is a common logic that can be reused in multiple endpoints."}

# @app.get("/endpoint1")
# def endpoint1(data = Depends(comman_logic)):
#     return data

# @app.get("/endpoint2")
# def endpoint2(data = Depends(comman_logic)):
#     return data

# def get_current_user():
#     # This is a placeholder for the actual logic to get the current user
#     return {"username": "satishraut",
#             "email": "satishraut@example.com"
#             }
# @app.get("/profile")
# def get_profile(user: dict = Depends(get_current_user)):
#     # This is a placeholder for the actual logic to get the user's profile
#     return {"username": user["username"],
#             "email": user["email"],
#             "profile": "This is the user's profile information."
#             }

# @app.get("/dashboard")
# def get_dashboard(user: dict = Depends(get_current_user)):
#     # This is a placeholder for the actual logic to get the user's dashboard
#     return {"username": user["username"],
#             "email": user["email"],
#             "dashboard": "This is the user's dashboard information."
#             }