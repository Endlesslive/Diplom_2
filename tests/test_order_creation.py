import pytest
import requests
import allure
from helpers import get_ingredients_ids


@allure.feature("Order Creation")
class TestOrderCreation:

    @allure.title("Создание заказа с авторизацией и ингредиентами")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_create_order_with_auth_and_ingredients(self, base_url, auth_headers):
        ingredients = get_ingredients_ids(base_url)
        payload = {"ingredients": ingredients[:3]}
        resp = requests.post(f"{base_url}/orders", json=payload, headers=auth_headers)
        assert resp.status_code == 200, \
            f"Ожидался статус 200, получен {resp.status_code}"
        body = resp.json()
        assert body["success"] is True, "Флаг success должен быть True"
        assert "order" in body, "В ответе отсутствует поле 'order'"
        assert "number" in body["order"], "У заказа отсутствует номер"

    @allure.title("Создание заказа без авторизации")
    @allure.severity(allure.severity_level.NORMAL)
    def test_create_order_without_auth(self, base_url):
        ingredients = get_ingredients_ids(base_url)
        payload = {"ingredients": ingredients[:2]}
        resp = requests.post(f"{base_url}/orders", json=payload)
        assert resp.status_code == 200, \
            f"Ожидался статус 200, получен {resp.status_code}"
        body = resp.json()
        assert body["success"] is True, "Флаг success должен быть True"
        assert "order" in body, "В ответе отсутствует поле 'order'"

    @allure.title("Создание заказа без ингредиентов")
    @allure.severity(allure.severity_level.NORMAL)
    def test_create_order_without_ingredients(self, base_url, auth_headers):
        payload = {"ingredients": []}
        resp = requests.post(f"{base_url}/orders", json=payload, headers=auth_headers)
        assert resp.status_code == 400, \
            f"Для пустого заказа ожидался статус 400, получен {resp.status_code}"
        body = resp.json()
        assert body["success"] is False, "Флаг success должен быть False"

    @allure.title("Создание заказа с неверными хешами ингредиентов")
    @allure.severity(allure.severity_level.NORMAL)
    def test_create_order_with_invalid_ingredients(self, base_url, auth_headers):
        payload = {"ingredients": ["invalid_hash_123", "invalid_hash_456"]}
        resp = requests.post(f"{base_url}/orders", json=payload, headers=auth_headers)
        assert resp.status_code == 500, \
            f"Для неверных хешей ожидался статус 500, получен {resp.status_code}"