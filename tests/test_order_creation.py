import pytest
import requests
import allure
from urls import BASE_URL  
from helpers import get_ingredients_ids


@allure.feature("Order Creation")
class TestOrderCreation:

    @allure.title("Создание заказа с авторизацией и ингредиентами")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_create_order_with_auth_and_ingredients(self, auth_headers):  
        ingredients = get_ingredients_ids(BASE_URL)  
        resp = requests.post(f"{BASE_URL}/orders", 
                            json={"ingredients": ingredients[:2]}, 
                            headers=auth_headers)
        assert resp.status_code == 200

    @allure.title("Создание заказа без авторизации")
    @allure.severity(allure.severity_level.NORMAL)
    def test_create_order_without_auth(self): 
        ingredients = get_ingredients_ids(BASE_URL)
        resp = requests.post(f"{BASE_URL}/orders", 
                            json={"ingredients": ingredients[:2]})
        assert resp.status_code == 200

    @allure.title("Создание заказа без ингредиентов")
    @allure.severity(allure.severity_level.NORMAL)
    def test_create_order_without_ingredients(self, auth_headers):  
        resp = requests.post(f"{BASE_URL}/orders", 
                            json={"ingredients": []}, 
                            headers=auth_headers)
        assert resp.status_code == 400

    @allure.title("Создание заказа с неверными хешами ингредиентов")
    @allure.severity(allure.severity_level.NORMAL)
    def test_create_order_with_invalid_ingredients(self, auth_headers):
        resp = requests.post(f"{BASE_URL}/orders",
                            json={"ingredients": ["invalid_hash"]},
                            headers=auth_headers)
        assert resp.status_code == 400  
        body = resp.json()
        assert body["success"] is False

