import pytest
import requests
import allure


@allure.feature("User Login")
class TestUserLogin:

    @allure.title("Успешный вход под существующим пользователем")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_login_existing_user(self, base_url, created_user):
        user_data, _, _ = created_user 
        payload = {
            "email": user_data["email"],
            "password": user_data["password"]
        }
        resp = requests.post(f"{base_url}/auth/login", json=payload)
        assert resp.status_code == 200, \
            f"Ожидался статус 200, получен {resp.status_code}"
        body = resp.json()
        assert body["success"] is True, "Флаг success должен быть True"
        assert "accessToken" in body, "В ответе отсутствует accessToken"
        assert "refreshToken" in body, "В ответе отсутствует refreshToken"
        assert body["user"]["email"] == user_data["email"], \
            "Email в ответе не совпадает"

    @allure.title("Вход с неверным логином и паролем")
    @allure.severity(allure.severity_level.NORMAL)
    def test_login_with_invalid_credentials(self, base_url):
        payload = {
            "email": "nonexistent@example.com",
            "password": "wrongpassword123"
        }
        resp = requests.post(f"{base_url}/auth/login", json=payload)
        assert resp.status_code == 401, \
            f"Для неверных данных ожидался статус 401, получен {resp.status_code}"
        body = resp.json()
        assert body["success"] is False, "Флаг success должен быть False"
