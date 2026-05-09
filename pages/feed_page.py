from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class FeedPage(BasePage):
    ALL_TIME_COUNTER = (By.XPATH, "//p[text()='Выполнено за все время:']/following-sibling::p[contains(@class, 'OrderFeed_number__2MbrQ')]")
    TODAY_COUNTER = (By.XPATH, "//p[text()='Выполнено за сегодня:']/following-sibling::p[contains(@class, 'OrderFeed_number__2MbrQ')]")
    WORK_IN_PROGRESS_LIST = (By.XPATH, "//ul[contains(@class, 'OrderFeed_orderListReady')]//li")

    def get_all_time_counter(self):
        text = self.get_text(self.ALL_TIME_COUNTER)
        return int(text) if text.isdigit() else 0

    def get_today_counter(self):
        text = self.get_text(self.TODAY_COUNTER)
        return int(text) if text.isdigit() else 0

    def get_work_numbers(self):
        elements = self.driver.find_elements(*self.WORK_IN_PROGRESS_LIST)
        numbers = []
        for el in elements:
            text = el.text.strip()
            clean = text.replace('#', '').strip()
            if clean.isdigit():
                # Удаляем ведущие нули для единообразия с номером из модального окна
                clean = clean.lstrip('0')
                if clean == '':
                    clean = '0'
                numbers.append(clean)
        return numbers