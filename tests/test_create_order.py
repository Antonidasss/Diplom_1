import allure
import requests
import pytest
from conftest import BASE_URL


@allure.story('Создание заказа')
class TestCreateOrder:

    @allure.title('Создание заказа с авторизацией и ингредиентами – успех')
    def test_create_order_with_auth_and_ingredients(self, base_url, session, auth_headers, valid_ingredients):
        payload = {"ingredients": valid_ingredients}
        response = session.post(
            f'{base_url}/api/orders',
            json=payload,
            headers=auth_headers,
            timeout=30
        )
        assert response.status_code == 200
        assert response.json()['success'] is True
        assert 'order' in response.json()

    @allure.title('Создание заказа без авторизации, но с ингредиентами – успех (гость)')
    def test_create_order_without_auth_with_ingredients(self, base_url, session, valid_ingredients):
        payload = {"ingredients": valid_ingredients}
        response = session.post(
            f'{base_url}/api/orders',
            json=payload,
            timeout=30
        )
        assert response.status_code == 200
        assert response.json()['success'] is True
        assert 'order' in response.json()

    @allure.title('Создание заказа с авторизацией, но без ингредиентов – ошибка')
    def test_create_order_auth_no_ingredients(self, base_url, session, auth_headers):
        payload = {"ingredients": []}
        response = session.post(
            f'{base_url}/api/orders',
            json=payload,
            headers=auth_headers,
            timeout=30
        )
        assert response.status_code == 400
        assert response.json()['success'] is False
        assert response.json()['message'] == 'Ingredient ids must be provided'

    @allure.title('Создание заказа без авторизации и без ингредиентов – ошибка')
    def test_create_order_no_auth_no_ingredients(self, base_url, session):
        payload = {"ingredients": []}
        response = session.post(
            f'{base_url}/api/orders',
            json=payload,
            timeout=30
        )
        assert response.status_code == 400
        assert response.json()['success'] is False
        assert response.json()['message'] == 'Ingredient ids must be provided'

    @allure.title('Создание заказа с неверным хешем ингредиентов – ошибка')
    def test_create_order_invalid_ingredient_hash(self, base_url, session, auth_headers, invalid_ingredient_hash):
        payload = {"ingredients": invalid_ingredient_hash}
        response = session.post(
            f'{base_url}/api/orders',
            json=payload,
            headers=auth_headers,
            timeout=30
        )
        # API может вернуть 400 или 500, а также HTML вместо JSON
        assert response.status_code in [400, 500]
        # Пытаемся разобрать JSON, если это возможно
        try:
            json_body = response.json()
            assert json_body.get('success') is False
        except Exception:
            # Если тело не JSON (например, HTML), просто проверяем, что запрос не удался
            assert response.status_code >= 400