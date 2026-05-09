import allure
import requests
import pytest
from conftest import BASE_URL  # не обязательно, но для ясности


@allure.story('Создание пользователя')
class TestCreateUser:

    @allure.title('Создание уникального пользователя – успех')
    def test_create_unique_user(self, base_url, session, unique_user_data):
        response = session.post(
            f'{base_url}/api/auth/register',
            json=unique_user_data,
            timeout=30
        )
        assert response.status_code == 200, f"Ожидался 200, получен {response.status_code}: {response.text}"
        assert response.json()['success'] is True
        assert response.json()['user']['email'] == unique_user_data['email']
        assert response.json()['user']['name'] == unique_user_data['name']
        assert 'accessToken' in response.json()

    @allure.title('Создание пользователя, который уже зарегистрирован – ошибка')
    def test_create_existing_user(self, base_url, session, existing_user_data):
        response = session.post(
            f'{base_url}/api/auth/register',
            json=existing_user_data,
            timeout=30
        )
        # API возвращает 403 или 409 при попытке создать существующего пользователя
        assert response.status_code in [403, 409]
        assert response.json()['success'] is False
        assert 'already exists' in response.json()['message'].lower() or 'required' in response.json()['message'].lower()

    @allure.title('Создание пользователя без обязательного поля email')
    def test_create_user_missing_email(self, base_url, session, unique_user_data):
        data = unique_user_data.copy()
        del data['email']
        response = session.post(
            f'{base_url}/api/auth/register',
            json=data,
            timeout=30
        )
        assert response.status_code == 403
        assert response.json()['success'] is False
        assert 'required' in response.json()['message'].lower()

    @allure.title('Создание пользователя без обязательного поля password')
    def test_create_user_missing_password(self, base_url, session, unique_user_data):
        data = unique_user_data.copy()
        del data['password']
        response = session.post(
            f'{base_url}/api/auth/register',
            json=data,
            timeout=30
        )
        assert response.status_code == 403
        assert response.json()['success'] is False
        assert 'required' in response.json()['message'].lower()

    @allure.title('Создание пользователя без обязательного поля name')
    def test_create_user_missing_name(self, base_url, session, unique_user_data):
        data = unique_user_data.copy()
        del data['name']
        response = session.post(
            f'{base_url}/api/auth/register',
            json=data,
            timeout=30
        )
        assert response.status_code == 403
        assert response.json()['success'] is False
        assert 'required' in response.json()['message'].lower()