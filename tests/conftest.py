import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.firefox.service import Service as FirefoxService
from webdriver_manager.firefox import GeckoDriverManager
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import allure
import os
import time

def pytest_addoption(parser):
    parser.addoption("--browser", action="store", default="chrome", help="Browser: chrome or firefox")

@pytest.fixture(params=["chrome", "firefox"])
def browser(request):
    browser_name = request.param
    if browser_name == "chrome":
        options = webdriver.ChromeOptions()
        chromedriver_path = "chromedriver.exe"
        if not os.path.exists(chromedriver_path):
            raise FileNotFoundError(f"ChromeDriver не найден по пути: {chromedriver_path}")
        service = ChromeService(executable_path=chromedriver_path)
        driver = webdriver.Chrome(service=service, options=options)
    elif browser_name == "firefox":
        options = webdriver.FirefoxOptions()
        service = FirefoxService(GeckoDriverManager().install())
        driver = webdriver.Firefox(service=service, options=options)
    else:
        raise ValueError("Unsupported browser")

    driver.maximize_window()
    driver.get("https://stellarburgers.education-services.ru/")

    # --- Принудительно закрываем модальное окно (для Firefox) ---
    wait = WebDriverWait(driver, 5)
    try:
        # Пытаемся закрыть через крестик (если модальное окно открыто)
        close_btn = driver.find_element(By.XPATH, "//button[contains(@class, 'Modal_close')]")
        driver.execute_script("arguments[0].click();", close_btn)
        time.sleep(0.5)
    except:
        pass
    try:
        # Если не получилось, пробуем ESC
        driver.find_element(By.TAG_NAME, "body").send_keys(Keys.ESCAPE)
        time.sleep(0.5)
    except:
        pass

    # --- Выполняем вход в аккаунт ---
    wait = WebDriverWait(driver, 10)

    # Клик по кнопке "Войти в аккаунт" с принудительным JavaScript-кликом (обходит перехват)
    login_btn = wait.until(EC.presence_of_element_located((By.XPATH, "//button[text()='Войти в аккаунт']")))
    driver.execute_script("arguments[0].click();", login_btn)

    # Поле email
    email_field = wait.until(EC.presence_of_element_located((By.NAME, "name")))
    email_field.clear()
    email_field.send_keys("1234@yamdex.ru")

    # Поле пароль
    password_field = driver.find_element(By.XPATH, "//input[@type='password']")  # более универсальный локатор
    password_field.clear()
    password_field.send_keys("Parol#123")

    # Кнопка "Войти"
    submit_btn = driver.find_element(By.XPATH, "//button[text()='Войти']")
    submit_btn.click()

    # Ждём, пока кнопка "Оформить заказ" станет видимой
    wait.until(EC.visibility_of_element_located((By.XPATH, "//button[text()='Оформить заказ']")))

    yield driver
    driver.quit()

@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()
    if rep.when == "call" and rep.failed:
        if "browser" in item.fixturenames:
            driver = item.funcargs["browser"]
            allure.attach(driver.get_screenshot_as_png(), name="screenshot", attachment_type=allure.attachment_type.PNG)