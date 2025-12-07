import requests
import allure

@allure.feature("User login")
class TestUserLogin:

    @allure.title("Успешный вход под существующим пользователем")
    def test_login_existing_user(self, base_url, created_user):
        user_data, _ = created_user
        resp = requests.post(
            f"{base_url}/auth/login",
            json={"email": user_data["email"], "password": user_data["password"]},
        )
        body = resp.json()
        assert resp.status_code == 200
        assert body["success"] is True
        assert "accessToken" in body

    @allure.title("Вход с неверным логином и паролем")
    def test_login_invalid_credentials(self, base_url):
        payload = {"email": "nonexistent@example.com", "password": "wrongpass"}
        resp = requests.post(f"{base_url}/auth/login", json=payload)
        body = resp.json()
        assert resp.status_code == 401 or resp.status_code == 404
        assert body["success"] is False
