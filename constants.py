# constants.py
BASE_URL = 'https://stellarburgers.education-services.ru'

# Эндпоинты API
ENDPOINT_REGISTER = '/api/auth/register'
ENDPOINT_LOGIN = '/api/auth/login'
ENDPOINT_ORDERS = '/api/orders'
ENDPOINT_INGREDIENTS = '/api/ingredients'

# Общие заголовки для всех запросов
DEFAULT_HEADERS = {
    'Content-Type': 'application/json',
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'
}

# Сообщения об ошибках
ERROR_USER_ALREADY_EXISTS = 'User already exists'
ERROR_EMAIL_OR_PASSWORD_INCORRECT = 'email or password are incorrect'
ERROR_INGREDIENT_IDS_REQUIRED = 'Ingredient ids must be provided'