from fastapi.testclient import TestClient
from app.main import app
from fastapi import status

client = TestClient(app)
def test_unit_test_endpoint(): # ✅ should Added "test_" prefix
    response = client.get("/test/")
    assert response.status_code == status.HTTP_200_OK
    assert response.json() == {"message": "Test1 endpoint is working!"}

def test_post_test_unit_test_endpoint(): # ✅ should Added "test_" prefix
    response = client.post("/post_test/", json={"one":"1", "two":5})
    assert response.status_code == status.HTTP_200_OK
    assert response.json() == {"one":"1", "two":5}