# API тесты для Stellar Burgers

## Установка

1. Клонировать репозиторий
2. Установить зависимости: `pip install -r requirements.txt`
3. Установить Allure (командная строка) – https://docs.qameta.io/allure/

## Запуск тестов и формирование отчёта Allure

```bash
pytest tests/ --alluredir=allure_results -v
allure serve allure_results