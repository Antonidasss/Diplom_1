from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from pages.base_page import BasePage

class IngredientModal(BasePage):
    MODAL = (By.XPATH, "//div[contains(@class, 'Modal')]")
    CLOSE_BTN = (By.XPATH, "//button[contains(@class, 'Modal_modal__close')]")

    def is_open(self):
        return self.is_visible(self.MODAL, timeout=3)

    def close(self):
        close_btn = self.wait.until(EC.presence_of_element_located(self.CLOSE_BTN))
        self.driver.execute_script("arguments[0].click();", close_btn)
        self.wait.until(EC.invisibility_of_element_located(self.MODAL))