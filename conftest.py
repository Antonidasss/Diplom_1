# conftest.py
import pytest
import time
from faker import Faker
from constants import BASE_URL, ENDPOINT_REGISTER
from helpers import requests_retry_session, generate_unique_user_data

fake = Faker()

@pytest.fixture(autouse=True)
def global_delay():
    """Задержка между тестами для снижения нагрузки на сервер"""
    yield
    time.sleep(1)

@pytest.fixture
def base_url():
    return BASE_URL

@pytest.fixture
def session():
    return requests_retry_session()

@pytest.fixture
def unique_user_data():
    """Генерация уникальных данных пользователя (без коллизий)"""
    return generate_unique_user_data(fake)

@pytest.fixture
def registered_user(base_url, session):
    """Регистрирует нового пользователя, повторяя попытку с новыми данными при конфликте"""
    max_attempts = 3
    for attempt in range(max_attempts):
        user_data = generate_unique_user_data(fake)
        response = session.post(
            base_url + ENDPOINT_REGISTER,
            json=user_data,
            timeout=30
        )
        if response.status_code == 200:
            token = response.json().get('accessToken')
            return {**user_data, 'token': token}
        elif response.status_code == 403 and 'already exists' in response.text:
            if attempt == max_attempts - 1:
                pytest.fail(f"Не удалось создать уникального пользователя после {max_attempts} попыток")
            continue
        else:
            pytest.fail(f"Неожиданный ответ при регистрации: {response.status_code} {response.text}")
    pytest.fail("Не удалось зарегистрировать пользователя")

@pytest.fixture
def auth_headers(registered_user):
    return {'Authorization': registered_user['token']}

@pytest.fixture
def existing_user_data(registered_user):
    """Возвращает данные уже существующего пользователя (того же, что registered_user)"""
    return {
        "email": registered_user['email'],
        "password": registered_user['password'],
        "name": registered_user['name']
    }

@pytest.fixture
def valid_ingredients(base_url, session):
    """Получение реальных ID ингредиентов для заказа"""
    from constants import ENDPOINT_INGREDIENTS
    response = session.get(base_url + ENDPOINT_INGREDIENTS, timeout=30)
    if response.status_code != 200:
        pytest.skip("Не удалось получить список ингредиентов")
    data = response.json().get('data', [])
    if len(data) >= 2:
        return [data[0]['_id'], data[1]['_id']]
    pytest.skip("Недостаточно ингредиентов для теста")

@pytest.fixture
def invalid_ingredient_hash():
    return ["invalid_hash_12345"]