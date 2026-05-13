# helpers.py
import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
from constants import DEFAULT_HEADERS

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

def generate_unique_user_data(faker, timestamp=None):
    """Генерирует абсолютно уникальные данные пользователя"""
    import time
    if timestamp is None:
        timestamp = str(int(time.time() * 1000))[-6:]
    return {
        "email": f"{faker.user_name()}_{timestamp}@{faker.domain_name()}",
        "password": faker.password(length=8),
        "name": faker.first_name()
    }