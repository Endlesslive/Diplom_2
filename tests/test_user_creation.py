import pytest
import requests
import allure
from urls import BASE_URL

@allure.feature("User Registration")
class TestUserCreation:

    @allure.title("Создание уникального пользователя")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_create_unique_user_success(self, new_user_data, delete_user):
        resp = requests.post(f"{BASE_URL}/auth/register", json=new_user_data)
        assert resp.status_code == 200, \
            f"Ожидался статус 200, получен {resp.status_code}"
        body = resp.json()
        assert body["success"] is True, "Флаг success должен быть True"
        assert "accessToken" in body, "В ответе отсутствует accessToken"
        assert body["user"]["email"] == new_user_data["email"], \
            "Email в ответе не совпадает с отправленным"
        delete_user(body.get("accessToken"))

    @allure.title("Создание пользователя, который уже зарегистрирован")
    @allure.severity(allure.severity_level.NORMAL)
    def test_create_existing_user_fails(self, created_user):
        user_data, _, _ = created_user 
        resp = requests.post(f"{BASE_URL}/auth/register", json=user_data)
        assert resp.status_code == 403, \
            f"Для дубликата ожидался статус 403, получен {resp.status_code}"
        body = resp.json()
        assert body["success"] is False, "Флаг success должен быть False"

    @allure.title("Создание пользователя без обязательного поля: {missing_field}")
    @allure.severity(allure.severity_level.NORMAL)
    @pytest.mark.parametrize("missing_field", ["email", "password", "name"])
    def test_create_user_without_required_field(self, new_user_data, missing_field):
        data = new_user_data.copy()
        data.pop(missing_field)
        resp = requests.post(f"{BASE_URL}/auth/register", json=data)
        assert resp.status_code == 403, \
            f"Без поля '{missing_field}' ожидался статус 403, получен {resp.status_code}"
        body = resp.json()
        assert body["success"] is False, "Флаг success должен быть False"