import logging
import requests
import pytest
from helpers import generate_unique_email, generate_password, generate_name
from urls import BASE_URL

logger = logging.getLogger(__name__)


@pytest.fixture
def new_user_data():
    return {
        "email": generate_unique_email(),
        "password": generate_password(),
        "name": generate_name(),
    }


@pytest.fixture
def delete_user():
    """Fixture for user cleanup"""
    users_to_delete = []
    
    def _add_user(access_token):
        if access_token:
            users_to_delete.append(access_token)
    
    yield _add_user
    
    for token in users_to_delete:
        try:
            headers = {"Authorization": token}
            requests.delete(f"{BASE_URL}/auth/user", headers=headers, timeout=5)
        except Exception as e:
            logger.warning(f"Failed to delete user: {e}")


@pytest.fixture
def created_user(new_user_data, delete_user):
    resp = requests.post(f"{BASE_URL}/auth/register", json=new_user_data)
    body = resp.json() if resp.status_code == 200 else {}
    access_token = body.get("accessToken", "")
    
    delete_user(access_token)
    
    return new_user_data, access_token, resp


@pytest.fixture
def auth_headers(created_user):
    _, token, _ = created_user
    return {"Authorization": token}
