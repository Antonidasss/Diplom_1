import allure
import requests
from conftest import BASE_URL


@allure.story('Логин пользователя')
class TestLoginUser:

    @allure.title('Вход под существующим пользователем – успех')
    def test_login_existing_user(self, base_url, session, registered_user):
        login_data = {
            "email": registered_user['email'],
            "password": registered_user['password']
        }
        response = session.post(
            f'{base_url}/api/auth/login',
            json=login_data,
            timeout=30
        )
        assert response.status_code == 200
        assert response.json()['success'] is True
        assert response.json()['user']['email'] == registered_user['email']
        assert 'accessToken' in response.json()
        assert 'refreshToken' in response.json()

    @allure.title('Вход с неверным паролем – ошибка')
    def test_login_invalid_credentials(self, base_url, session, registered_user):
        login_data = {
            "email": registered_user['email'],
            "password": "wrong_password"
        }
        response = session.post(
            f'{base_url}/api/auth/login',
            json=login_data,
            timeout=30
        )
        assert response.status_code == 401
        assert response.json()['success'] is False
        assert response.json()['message'] == 'email or password are incorrect'

    @allure.title('Вход с несуществующим email – ошибка')
    def test_login_nonexistent_email(self, base_url, session):
        login_data = {
            "email": "nonexistent@example.com",
            "password": "anypass"
        }
        response = session.post(
            f'{base_url}/api/auth/login',
            json=login_data,
            timeout=30
        )
        assert response.status_code == 401
        assert response.json()['success'] is False
        assert response.json()['message'] == 'email or password are incorrect'