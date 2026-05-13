# test_login_user.py
import allure
from constants import BASE_URL, ENDPOINT_LOGIN, ERROR_EMAIL_OR_PASSWORD_INCORRECT

@allure.story('Логин пользователя')
class TestLoginUser:

    @allure.title('Вход под существующим пользователем – успех')
    def test_login_existing_user(self, base_url, session, registered_user):
        login_data = {
            "email": registered_user['email'],
            "password": registered_user['password']
        }
        response = session.post(
            base_url + ENDPOINT_LOGIN,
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
            base_url + ENDPOINT_LOGIN,
            json=login_data,
            timeout=30
        )
        assert response.status_code == 401
        assert response.json()['success'] is False
        # Полная проверка сообщения
        assert response.json()['message'] == ERROR_EMAIL_OR_PASSWORD_INCORRECT

    @allure.title('Вход с несуществующим email – ошибка')
    def test_login_nonexistent_email(self, base_url, session):
        login_data = {
            "email": "nonexistent@example.com",
            "password": "anypass"
        }
        response = session.post(
            base_url + ENDPOINT_LOGIN,
            json=login_data,
            timeout=30
        )
        assert response.status_code == 401
        assert response.json()['success'] is False
        # Такое же сообщение
        assert response.json()['message'] == ERROR_EMAIL_OR_PASSWORD_INCORRECT