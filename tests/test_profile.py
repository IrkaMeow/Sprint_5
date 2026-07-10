from data import Data
from locators import Locators
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class TestProfile:
    # переход по клику на «Личный кабинет»
    def test_to_personal_account(self, driver, login_user):
        # авторизуемся в аккаунте
        login_user()

        # кликаем на кнопку Личный кабинет
        account_button = WebDriverWait(driver, 5).until(EC.visibility_of_element_located(Locators.ACCOUNT_BUTTON))
        account_button.click()

        profile_link = WebDriverWait(driver, 5).until(EC.visibility_of_element_located(Locators.PROFILE_LINK))
        assert profile_link.is_displayed()

    # переход по клику на «Конструктор»
    def test_from_profile_to_constructor_by_button(self, driver, login_user):
        # авторизуемся в аккаунте
        login_user()

        # кликаем на кнопку Личный кабинет
        account_button = WebDriverWait(driver, 5).until(EC.visibility_of_element_located(Locators.ACCOUNT_BUTTON))
        account_button.click()

        # проверяем, что мы в личном кабинете
        WebDriverWait(driver,5).until(EC.url_contains(Data.PROFILE_URL))

        # кликаем на кнопку Конструктор
        constructor_button = WebDriverWait(driver, 5).until(EC.visibility_of_element_located(Locators.CONSTRUCTOR_BUTTON))
        constructor_button.click()

        # проверяем что мы видим текст заголовка конструктора
        constructor_header = WebDriverWait(driver, 5).until(EC.visibility_of_element_located(Locators.CONSTRUCTOR_HEADER))
        assert constructor_header.is_displayed()

    # переход по клику на логотип Stellar Burgers
    def test_from_profile_to_constructor_by_logo(self, driver, login_user):
        # авторизуемся в аккаунте
        login_user()

        # кликаем на кнопку Личный кабинет
        account_button = WebDriverWait(driver, 5).until(EC.visibility_of_element_located(Locators.ACCOUNT_BUTTON))
        account_button.click()

        # проверяем, что мы в личном кабинете
        WebDriverWait(driver,5).until(EC.url_contains(Data.PROFILE_URL))

        # кликаем на лого
        logo_button = WebDriverWait(driver, 5).until(EC.visibility_of_element_located(Locators.LOGO_BUTTON))
        logo_button.click()

        # проверяем, что мы видим текст заголовка конструктора
        constructor_header = WebDriverWait(driver, 5).until(EC.visibility_of_element_located(Locators.CONSTRUCTOR_HEADER))
        assert constructor_header.is_displayed()

    # выход по кнопке «Выйти» в личном кабинете
    def test_logout_from_personal_account(self, driver, login_user):
        # авторизуемся в аккаунте
        login_user()

        # кликаем на кнопку Личный кабинет
        account_button = WebDriverWait(driver, 5).until(EC.visibility_of_element_located(Locators.ACCOUNT_BUTTON))
        account_button.click()

        # проверяем, что мы в личном кабинете
        WebDriverWait(driver,5).until(EC.url_contains(Data.PROFILE_URL))

        # кликаем на кнопку Выход
        logout_button = WebDriverWait(driver, 5).until(EC.visibility_of_element_located(Locators.LOGOUT_BUTTON))
        logout_button.click()

        # проверяем, что мы на странице авторизации
        WebDriverWait(driver,5).until(EC.url_contains(Data.LOGIN_URL))
        assert driver.current_url == Data.LOGIN_URL
