import pytest
import requests
import allure
from urls import BASE_URL 

@allure.feature("User Login")
class TestUserLogin:

    @allure.title("Успешный вход под существующим пользователем")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_login_existing_user(self, created_user): 
        user_data, _, _ = created_user
        login_data = {"email": user_data["email"], "password": user_data["password"]}
        resp = requests.post(f"{BASE_URL}/auth/login", json=login_data)
        assert resp.status_code == 200
        body = resp.json()
        assert body["success"] is True
        assert "accessToken" in body

    @allure.title("Вход с неверным логином и паролем")
    @allure.severity(allure.severity_level.NORMAL)
    def test_login_with_invalid_credentials(self): 
        login_data = {"email": "wrong@example.com", "password": "wrongpassword"}
        resp = requests.post(f"{BASE_URL}/auth/login", json=login_data)
        assert resp.status_code == 401
        body = resp.json()
        assert body["success"] is False
