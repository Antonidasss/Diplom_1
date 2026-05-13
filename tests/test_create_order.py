# test_create_order.py
import allure
from constants import BASE_URL, ENDPOINT_ORDERS, ERROR_INGREDIENT_IDS_REQUIRED

@allure.story('Создание заказа')
class TestCreateOrder:

    @allure.title('Создание заказа с авторизацией и ингредиентами – успех')
    def test_create_order_with_auth_and_ingredients(self, base_url, session, auth_headers, valid_ingredients):
        payload = {"ingredients": valid_ingredients}
        response = session.post(
            base_url + ENDPOINT_ORDERS,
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
            base_url + ENDPOINT_ORDERS,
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
            base_url + ENDPOINT_ORDERS,
            json=payload,
            headers=auth_headers,
            timeout=30
        )
        assert response.status_code == 400
        assert response.json()['success'] is False
        assert response.json()['message'] == ERROR_INGREDIENT_IDS_REQUIRED

    @allure.title('Создание заказа без авторизации и без ингредиентов – ошибка')
    def test_create_order_no_auth_no_ingredients(self, base_url, session):
        payload = {"ingredients": []}
        response = session.post(
            base_url + ENDPOINT_ORDERS,
            json=payload,
            timeout=30
        )
        assert response.status_code == 400
        assert response.json()['success'] is False
        assert response.json()['message'] == ERROR_INGREDIENT_IDS_REQUIRED

    @allure.title('Создание заказа с неверным хешем ингредиентов – ошибка')
    def test_create_order_invalid_ingredient_hash(self, base_url, session, auth_headers, invalid_ingredient_hash):
        payload = {"ingredients": invalid_ingredient_hash}
        response = session.post(
            base_url + ENDPOINT_ORDERS,
            json=payload,
            headers=auth_headers,
            timeout=30
        )
        assert response.status_code in [400, 500]
        try:
            json_body = response.json()
            assert json_body.get('success') is False
        except Exception:
            assert response.status_code >= 400