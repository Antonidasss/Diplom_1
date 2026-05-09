import pytest
import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
from faker import Faker
import time

fake = Faker()
BASE_URL = 'https://stellarburgers.education-services.ru'

# Общие заголовки для всех запросов
DEFAULT_HEADERS = {
    'Content-Type': 'application/json',
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'
}

def requests_retry_session():
    """Сессия с повторными попытками при сбоях соединения и 5xx ошибках"""
    session = requests.Session()
    session.headers.update(DEFAULT_HEADERS)
    retry = Retry(
        total=3,
        backoff_factor=1.0,
        status_forcelist=(500, 502, 503, 504),
        allowed_methods=frozenset({'GET', 'POST', 'PUT', 'DELETE'}),
        raise_on_status=False
    )
    adapter = HTTPAdapter(max_retries=retry)
    session.mount('http://', adapter)
    session.mount('https://', adapter)
    return session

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

def generate_unique_user_data():
    """Генерирует уникальные данные, избегая коллизий email (добавляет timestamp)"""
    unique_suffix = str(int(time.time() * 1000))[-6:]
    return {
        "email": f"{fake.user_name()}_{unique_suffix}@{fake.domain_name()}",
        "password": fake.password(length=8),
        "name": fake.first_name()
    }

@pytest.fixture
def unique_user_data():
    """Генерация уникальных данных пользователя (без коллизий)"""
    return generate_unique_user_data()

@pytest.fixture
def registered_user(base_url, session):
    """Регистрирует нового пользователя, повторяя попытку с новыми данными при конфликте"""
    max_attempts = 3
    for attempt in range(max_attempts):
        user_data = generate_unique_user_data()
        response = session.post(
            f'{base_url}/api/auth/register',
            json=user_data,
            timeout=30
        )
        if response.status_code == 200:
            token = response.json().get('accessToken')
            return {**user_data, 'token': token}
        elif response.status_code == 403 and 'already exists' in response.text:
            # Конфликт email, пробуем ещё раз с новыми данными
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
    response = session.get(f'{base_url}/api/ingredients', timeout=30)
    if response.status_code != 200:
        pytest.skip("Не удалось получить список ингредиентов")
    data = response.json().get('data', [])
    if len(data) >= 2:
        return [data[0]['_id'], data[1]['_id']]
    pytest.skip("Недостаточно ингредиентов для теста")

@pytest.fixture
def invalid_ingredient_hash():
    return ["invalid_hash_12345"]