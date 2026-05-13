# test_create_user.py
import allure
from constants import BASE_URL, ENDPOINT_REGISTER, ERROR_USER_ALREADY_EXISTS

@allure.story('Создание пользователя')
class TestCreateUser:

    @allure.title('Создание уникального пользователя – успех')
    def test_create_unique_user(self, base_url, session, unique_user_data):
        response = session.post(
            base_url + ENDPOINT_REGISTER,
            json=unique_user_data,
            timeout=30
        )
        assert response.status_code == 200
        assert response.json()['success'] is True
        assert response.json()['user']['email'] == unique_user_data['email']
        assert response.json()['user']['name'] == unique_user_data['name']
        assert 'accessToken' in response.json()

    @allure.title('Создание пользователя, который уже зарегистрирован – ошибка')
    def test_create_existing_user(self, base_url, session, existing_user_data):
        response = session.post(
            base_url + ENDPOINT_REGISTER,
            json=existing_user_data,
            timeout=30
        )
        # Ожидаем 403 или 409, сообщение должно быть точным
        assert response.status_code in [403, 409]
        assert response.json()['success'] is False
        # Проверяем полное сообщение об ошибке
        assert response.json()['message'] == ERROR_USER_ALREADY_EXISTS

    @allure.title('Создание пользователя без обязательного поля email')
    def test_create_user_missing_email(self, base_url, session, unique_user_data):
        data = unique_user_data.copy()
        del data['email']
        response = session.post(
            base_url + ENDPOINT_REGISTER,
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
            base_url + ENDPOINT_REGISTER,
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
            base_url + ENDPOINT_REGISTER,
            json=data,
            timeout=30
        )
        assert response.status_code == 403
        assert response.json()['success'] is False
        assert 'required' in response.json()['message'].lower()