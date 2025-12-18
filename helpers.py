import uuid
import requests

def generate_unique_email() -> str:
    return f"qa_{uuid.uuid4().hex[:10]}@example.com"

def generate_password() -> str:
    return uuid.uuid4().hex[:12]

def generate_name() -> str:
    return "Test User"

def get_ingredients_ids(base_url: str) -> list:
    resp = requests.get(f"{base_url}/ingredients")
    assert resp.status_code == 200, \
        f"Не удалось получить ингредиенты: статус {resp.status_code}"
    body = resp.json()
    return [item["_id"] for item in body["data"]]