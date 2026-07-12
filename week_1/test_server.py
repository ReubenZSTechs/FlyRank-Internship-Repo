from fastapi.testclient import TestClient
from server import app


client = TestClient(app=app)

def test_hello_endpoint():
    response = client.get("/api/hello")
    assert response.status_code == 200
    assert response.json() == {"message": "Hello World"}
    assert response.headers['content-type'] == "application/json"


def test_hello_person_endpoint():
    name_arr = ["Reuben", "FlyRank"]
    for name in name_arr:
        label = f"Hello, {name}"
        response = client.get(f"/api/hello/{name}")
        assert response.status_code == 200
        assert response.json() == {"message": label}


def test_unknown_endpoint():
    response = client.get(f"api/unknown")
    assert response.status_code == 404