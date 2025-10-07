import pytest
from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

# фикстура для регистрации тестового пользователя
@pytest.fixture(scope="module")
def test_user():
    username = "testuser"
    password = "testpass"
    response = client.post("/auth/register", json={"username": username, "password": password})
    assert response.status_code == 200
    token = response.json()["access_token"]
    return {"username": username, "password": password, "token": token}

def test_login_success(test_user):
    response = client.post("/auth/login", data={"username": test_user["username"], "password": test_user["password"]})
    assert response.status_code == 200
    data = response.json()
    assert "access_token" in data
    assert data["token_type"] == "bearer"

def test_login_failure():
    response = client.post("/auth/login", data={"username": "wrong", "password": "wrong"})
    assert response.status_code == 401
