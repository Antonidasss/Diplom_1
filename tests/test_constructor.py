import allure
from selenium.webdriver.common.by import By
from pages.main_page import MainPage

@allure.feature("Основная функциональность")
class TestConstructor:

    @allure.story("Переход на Конструктор")
    def test_transition_to_constructor(self, browser):
        main_page = MainPage(browser)
        main_page.add_ingredient("Флюоресцентная булка R2-D3")
        main_page.click_feed()
        main_page.click_constructor()
        assert main_page.is_visible(main_page.ORDER_BTN), "Кнопка 'Оформить заказ' не отображается"

    @allure.story("Переход в Ленту заказов")
    def test_transition_to_feed(self, browser):
        main_page = MainPage(browser)
        main_page.click_feed()
        feed_counter = (By.XPATH, "//p[text()='Выполнено за все время:']/following-sibling::p[contains(@class, 'OrderFeed_number__2MbrQ')]")
        assert main_page.is_visible(feed_counter), "Страница ленты заказов не открылась"

    @allure.story("Открытие модального окна ингредиента")
    def test_ingredient_modal_open(self, browser):
        main_page = MainPage(browser)
        modal = main_page.click_ingredient("Флюоресцентная булка R2-D3")
        assert modal.is_open(), "Модальное окно не появилось"
        modal.close()

    @allure.story("Закрытие модального окна ингредиента крестиком")
    def test_ingredient_modal_close(self, browser):
        main_page = MainPage(browser)
        modal = main_page.click_ingredient("Флюоресцентная булка R2-D3")
        assert modal.is_open()
        modal.close()
        assert not modal.is_open(), "Модальное окно не закрылось"

    @allure.story("Увеличение счётчика ингредиента при добавлении")
    def test_ingredient_counter_increases(self, browser):
        main_page = MainPage(browser)
        ingredient = "Соус Spicy-X"
        before = main_page.get_ingredient_counter(ingredient)
        main_page.add_ingredient(ingredient)
        after = main_page.get_ingredient_counter(ingredient)
        assert after == before + 1, f"Счётчик не увеличился: {before} -> {after}"