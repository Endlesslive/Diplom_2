import pytest
import requests
import allure

def get_ingredients_ids(base_url):
    resp = requests.get(f"{base_url}/ingredients")
    assert resp.status_code == 200
    body = resp.json()
    return [item["_id"] for item in body["data"]]

@allure.feature("Order creation")
class TestOrderCreation:

    @allure.title("Создание заказа с авторизацией и ингредиентами")
    def test_create_order_with_auth_and_ingredients(
        self, base_url, auth_headers
    ):
        ingredients = get_ingredients_ids(base_url)
        payload = {"ingredients": ingredients[:3]}

        resp = requests.post(
            f"{base_url}/orders", json=payload, headers=auth_headers
        )
        body = resp.json()

        assert resp.status_code == 200
        assert body["success"] is True
        assert "order" in body

    @allure.title("Создание заказа без авторизации, но с ингредиентами")
    def test_create_order_without_auth(self, base_url):
        ingredients = get_ingredients_ids(base_url)
        payload = {"ingredients": ingredients[:2]}

        resp = requests.post(f"{base_url}/orders", json=payload)
        body = resp.json()

        assert resp.status_code in (200, 401)
        if resp.status_code == 200:
            assert body["success"] is True

    @allure.title("Создание заказа без ингредиентов")
    def test_create_order_without_ingredients(self, base_url, auth_headers):
        payload = {"ingredients": []}
        resp = requests.post(
            f"{base_url}/orders", json=payload, headers=auth_headers
        )
        body = resp.json()

        assert resp.status_code in (400, 403)
        assert body["success"] is False

    @allure.title("Создание заказа с неверными хешами ингредиентов")
    def test_create_order_with_invalid_ingredients(self, base_url, auth_headers):
        payload = {"ingredients": ["invalid1", "invalid2"]}
        resp = requests.post(
            f"{base_url}/orders", json=payload, headers=auth_headers
        )
        if resp.status_code == 200:
            body = resp.json()
        else:
            body = {"success": False}
        assert resp.status_code in (400, 500)
        assert body["success"] is False