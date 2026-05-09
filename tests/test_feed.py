import allure
from pages.main_page import MainPage
from pages.feed_page import FeedPage
from selenium.webdriver.support.ui import WebDriverWait
import time

@allure.feature("Лента заказов")
class TestFeed:

    @allure.story("Увеличение счётчика 'Выполнено за всё время' после создания заказа")
    def test_all_time_counter_increases(self, browser):
        main_page = MainPage(browser)
        main_page.click_feed()
        feed_page = FeedPage(browser)
        all_time_before = feed_page.get_all_time_counter()

        main_page.click_constructor()
        main_page.add_ingredient("Флюоресцентная булка R2-D3")
        main_page.add_ingredient("Соус Spicy-X")
        order_modal = main_page.place_order()
        order_modal.close()

        main_page.click_feed()
        feed_page.long_wait.until(lambda d: feed_page.get_all_time_counter() == all_time_before + 1)
        assert feed_page.get_all_time_counter() == all_time_before + 1

    @allure.story("Увеличение счётчика 'Выполнено за сегодня' после создания заказа")
    def test_today_counter_increases(self, browser):
        main_page = MainPage(browser)
        main_page.click_feed()
        feed_page = FeedPage(browser)
        today_before = feed_page.get_today_counter()

        main_page.click_constructor()
        main_page.add_ingredient("Флюоресцентная булка R2-D3")
        main_page.add_ingredient("Соус Spicy-X")
        order_modal = main_page.place_order()
        order_modal.close()

        main_page.click_feed()
        feed_page.long_wait.until(lambda d: feed_page.get_today_counter() == today_before + 1)
        assert feed_page.get_today_counter() == today_before + 1

    @allure.story("Номер заказа появляется в разделе 'В работе'")
    def test_order_number_in_work_section(self, browser):
        main_page = MainPage(browser)
        main_page.add_ingredient("Флюоресцентная булка R2-D3")
        main_page.add_ingredient("Соус Spicy-X")
        order_modal = main_page.place_order()
        order_number = order_modal.get_order_number()
        print(f"\n[DEBUG] Номер заказа из модального окна: {order_number}")
        order_modal.close()

        main_page.click_feed()
        feed_page = FeedPage(browser)
        # Даём время на загрузку ленты
        time.sleep(2)

        def check_number(driver):
            numbers = feed_page.get_work_numbers()
            print(f"[DEBUG] Номера в разделе 'В работе': {numbers}")
            return order_number in numbers

        WebDriverWait(browser, 60).until(check_number)
        assert order_number in feed_page.get_work_numbers()