from pydantic import BaseModel
from fastapi import FastAPI, Request
import requests
from bs4 import BeautifulSoup
import time

# Cache storage
cache_data = []
last_fetch = 0

app = FastAPI()

@app.get("/news")
def get_news():
    global cache_data, last_fetch
    start_time = time.time()
    if start_time - last_fetch > 60:  # Return fresh data if more than 60 seconds since last fetch
        print("Fetching fresh data")
        url = "https://news.ycombinator.com/"
        response = requests.get(url)
        soup = BeautifulSoup(response.text, "html.parser")
        cache_data = [item.text for item in soup.find_all("span", class_="titleline")]
        last_fetch = time.time()
    else:
        print("Returning cached data")
    
    end = time.time()
    print(f"Time taken to fetch data: {round(end - start_time, 4)} seconds")
    return {"time_taken": round(end - start_time, 4), "data": cache_data}

# Rate Limiter
from slowapi import Limiter
from slowapi.util import get_remote_address
from slowapi.errors import RateLimitExceeded
from fastapi.responses import JSONResponse

# Limiter setup
limiter = Limiter(key_func=get_remote_address)
app.state.limiter = limiter

# Error handler for rate limit exceeded
@app.exception_handler(RateLimitExceeded)
def rate_limit_handler(request, exc):
    return JSONResponse(
        status_code=429,
        content={"message": "Rate limit exceeded. Please try again later."},
    )

# Test Rate Limiter data
@app.get("/data")
@limiter.limit("5/minute")  # Limit to 5 requests per minute
def get_data(request: Request):
    return {"message": 
            "This is a rate-limited endpoint. You can make 5 requests per minute."}