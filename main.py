from pydantic import BaseModel
from fastapi import FastAPI, Request
import time
app = FastAPI()

@app.middleware("http")
async def log_middleware(request: Request, call_next):
    start_time = time.time()
    response = await call_next(request)
    process_time = time.time() - start_time
    print(f"Request: {request.method} {request.url} completed in {process_time:.4f} seconds")
    return response

# @app.middleware("http")
# async def my_middleware(request: Request, call_next):
#     # Perform some action before the request is processed
#     print("Before request")

#     response = await call_next(request)

#     # Perform some action after the request is processed
#     print("After request")

#     return response
