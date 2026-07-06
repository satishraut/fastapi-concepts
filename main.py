from pydantic import BaseModel
from fastapi import FastAPI
import time
import asyncio

app = FastAPI()

# what is Async?
# it is a way to write concurrent code using the async/await syntax. 
# It allows you to write code that can perform multiple tasks at 
# the same time without blocking the execution of other tasks. 
# This is particularly useful for I/O-bound operations, 
# such as making network requests or reading/writing files, 
# where you can await the completion of these operations without blocking the main thread.
@app.get("/")
async def read_root():
    await asyncio.sleep(5)  # Simulating a long-running task
    return {"message": "Async, API!"}

# Synchronous task
# def task():
#     time.sleep(5)
#     return "Task completed"

# Asynchronous task
# async def task():
#     await asyncio.sleep(5)
#     return "Task completed"