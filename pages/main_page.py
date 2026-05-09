from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from pages.base_page import BasePage
from pages.ingredient_modal import IngredientModal
from pages.order_modal import OrderModal
import time

class MainPage(BasePage):
    CONSTRUCTOR_BTN = (By.XPATH, "//a[contains(@class, 'AppHeader_header__link')]//p[text()='Конструктор']/ancestor::a")
    FEED_BTN = (By.XPATH, "//a[contains(@class, 'AppHeader_header__link')]//p[text()='Лента Заказов']/ancestor::a")
    ORDER_BTN = (By.XPATH, "//button[text()='Оформить заказ']")
    BASKET_TARGET = (By.XPATH, "//section[contains(@class, 'BurgerConstructor_basket')]")

    def ingredient_card(self, name):
        return (By.XPATH, f"//a[contains(@class, 'BurgerIngredient_ingredient')]//p[text()='{name}']/ancestor::a")

    def get_counter(self, name):
        return (By.XPATH, f"//a[contains(@class, 'BurgerIngredient_ingredient')]//p[text()='{name}']/ancestor::a//div[contains(@class, 'counter')]/p[contains(@class, 'counter_counter__num')]")

    def __init__(self, driver):
        super().__init__(driver)
        self.driver.get("https://stellarburgers.education-services.ru/")
        self.wait.until(EC.presence_of_element_located(self.CONSTRUCTOR_BTN))

    def click_constructor(self):
        self.safe_click(self.CONSTRUCTOR_BTN)

    def click_feed(self):
        self.safe_click(self.FEED_BTN)

    def click_ingredient(self, ingredient_name):
        self._close_modal_if_present()
        self.safe_click(self.ingredient_card(ingredient_name))
        return IngredientModal(self.driver)

    def add_ingredient(self, ingredient_name):
        self._close_modal_if_present()
        source = self.ingredient_card(ingredient_name)
        target = self.BASKET_TARGET
        self.drag_and_drop(source, target)

    def get_ingredient_counter(self, ingredient_name):
        locator = self.get_counter(ingredient_name)
        try:
            text = self.get_text(locator, timeout=2)
            return int(text) if text.isdigit() else 0
        except:
            return 0

    def place_order(self):
        self.long_wait.until(EC.element_to_be_clickable(self.ORDER_BTN))
        self.safe_click(self.ORDER_BTN)
        order_number_locator = (By.XPATH, "//div[contains(@class, 'Modal')]//h2[contains(@class, 'Modal')]")
        self.long_wait.until(EC.visibility_of_element_located(order_number_locator))
        return OrderModal(self.driver)

    def _close_modal_if_present(self):
        try:
            overlay = self.driver.find_element(By.CLASS_NAME, "Modal_modal_overlay__x2ZCr")
            if overlay.is_displayed():
                close_btn = self.driver.find_element(By.XPATH, "//button[contains(@class, 'Modal_modal__close')]")
                self.driver.execute_script("arguments[0].click();", close_btn)
                time.sleep(0.5)
        except:
            pass