
from fastapi.testclient import TestClient

from main import app

client = TestClient(app)

def test_read_root():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"message": "hello, Satish"}

def test_add_numbers():
    response = client.get("/add?a=3&b=5")
    assert response.status_code == 200
    assert response.json() == {"result": 8}

# Test with negative numbers
def test_add_negative_numbers():
    response = client.get("/add?a=-3&b=-5")
    assert response.status_code == 200
    assert response.json() == {"result": -8}