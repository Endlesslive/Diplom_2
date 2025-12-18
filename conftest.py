import os
import pytest
import requests
from helpers import generate_unique_email, generate_password, generate_name


BASE_URL = os.getenv("BASE_URL","https://stellarburgers.education-services.ru/api")

@pytest.fixture(scope="session")
def base_url():
    return BASE_URL

@pytest.fixture
def new_user_data():
    return {
        "email": generate_unique_email(),
        "password": generate_password(),
        "name": generate_name(),
    }

@pytest.fixture
def created_user(base_url, new_user_data):
    resp = requests.post(f"{base_url}/auth/register", json=new_user_data)
    body = resp.json() if resp.status_code == 200 else {}
    access_token = body.get("accessToken", "")
    yield new_user_data, access_token, resp
    if access_token:
        try:
            headers = {"Authorization": access_token}
            requests.delete(f"{base_url}/auth/user", headers=headers, timeout=5)
        except Exception as e:
            print(f"Предупреждение: не удалось удалить пользователя - {e}")

@pytest.fixture
def auth_headers(created_user):
    _, token, _ = created_user
    return {"Authorization": token}