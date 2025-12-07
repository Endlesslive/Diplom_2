import os
import uuid
import pytest
import requests

BASE_URL = os.getenv(
    "BASE_URL",
    "https://stellarburgers.education-services.ru/api"
)

@pytest.fixture(scope="session")
def base_url():
    return BASE_URL

def generate_unique_email() -> str:
    return f"qa_{uuid.uuid4().hex[:10]}@example.com"

def generate_password() -> str:
    return uuid.uuid4().hex[:12]

@pytest.fixture
def new_user_data():
    return {
        "email": generate_unique_email(),
        "password": generate_password(),
        "name": "Test User",
    }

@pytest.fixture
def created_user(base_url, new_user_data):
    resp = requests.post(f"{base_url}/auth/register", json=new_user_data)
    assert resp.status_code == 200
    body = resp.json()
    access_token = body["accessToken"]
    yield new_user_data, access_token

    # попытка очистки (если API это позволяет)
    try:
        headers = {"Authorization": access_token}
        requests.delete(f"{base_url}/auth/user", headers=headers)
    except Exception:
        pass

@pytest.fixture
def auth_headers(created_user):
    _, token = created_user
    return {"Authorization": token}
