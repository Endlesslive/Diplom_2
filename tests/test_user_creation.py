import pytest
import requests
import allure

@allure.feature("User registration")
class TestUserCreation:

    @allure.title("Создание уникального пользователя")
    def test_create_unique_user_success(self, base_url, new_user_data):
        resp = requests.post(f"{base_url}/auth/register", json=new_user_data)
        body = resp.json()

        assert resp.status_code == 200
        assert body["success"] is True
        assert "accessToken" in body
        assert body["user"]["email"] == new_user_data["email"]

    @allure.title("Создание пользователя, который уже зарегистрирован")
    def test_create_existing_user_fails(self, base_url, created_user):
        user_data, _ = created_user

        resp = requests.post(f"{base_url}/auth/register", json=user_data)
        body = resp.json()

        assert resp.status_code == 403
        assert body["success"] is False

    @allure.title("Создание пользователя без обязательного поля")
    @pytest.mark.parametrize("missing_field", ["email", "password", "name"])
    def test_create_user_without_required_field(
        self, base_url, new_user_data, missing_field
    ):
        data = new_user_data.copy()
        data.pop(missing_field)
        resp = requests.post(f"{base_url}/auth/register", json=data)
        body = resp.json()

        assert resp.status_code == 403 or resp.status_code == 400
        assert body["success"] is False
