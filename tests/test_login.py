from data import Data
from locators import Locators
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class TestLogin:
    # вход по кнопке «Войти в аккаунт» на главной
    def test_successful_login_with_button_main(self, driver, login_user):
        # переходим на главную страницу
        driver.get(Data.MAIN_URL)

        # кликаем на кнопку Войти в аккаунт
        login_main_button = WebDriverWait(driver, 5).until(EC.visibility_of_element_located(Locators.LOGIN_MAIN_BUTTON))
        login_main_button.click()

        # вызываем фикстуру в нужный нам момент
        login_user()

        # проверяем, что мы успешно авторизовались и видим кнопку оформить заказ
        order_button = WebDriverWait(driver, 5).until(EC.visibility_of_element_located(Locators.ORDER_BUTTON))
        assert order_button.is_displayed()

    # вход через кнопку личный кабинет
    def test_successful_login_with_personal_account(self, driver, login_user):
        # переходим на главную страницу
        driver.get(Data.MAIN_URL) 
        # кликаем на кнопку Личный кабинет
        login_main_button = WebDriverWait(driver, 5).until(EC.visibility_of_element_located(Locators.ACCOUNT_BUTTON))
        login_main_button.click()

        # вызываем фикстуру в нужный нам момент
        login_user()

        # проверяем, что мы успешно авторизовались и видим кнопку оформить заказ
        order_button = WebDriverWait(driver, 5).until(EC.visibility_of_element_located(Locators.ORDER_BUTTON))
        assert order_button.is_displayed()

    # вход через кнопку в форме регистрации
    def test_successful_by_form_registration(self, driver, login_user):
        # переходим на страницу регистрации
        driver.get(Data.REGISTRATION_URL)

        # кликаем на ссылку Войти
        login_from_reg_link = WebDriverWait(driver, 5).until(EC.visibility_of_element_located(Locators.LOGIN_LINK))
        login_from_reg_link.click()

        # вызываем фикстуру
        login_user()
        # проверяем, что мы успешно авторизовались и видим кнопку оформить заказ
        order_button = WebDriverWait(driver, 5).until(EC.visibility_of_element_located(Locators.ORDER_BUTTON))
        assert order_button.is_displayed()

    # вход через кнопку восстановления пароля
    def test_successful_by_forgot_password_form(self, driver, login_user):
        # кликаем на ссылку Восстановить пароль
        forgot_password_link = WebDriverWait(driver, 5).until(EC.visibility_of_element_located(Locators.FORGOT_PASSWORD_LINK))
        forgot_password_link.click()

        # кликаем на ссылку Войти
        login_from_reg_link = WebDriverWait(driver, 5).until(EC.visibility_of_element_located(Locators.LOGIN_LINK))
        login_from_reg_link.click()

        # вызываем фикстуру
        login_user()
        # проверяем, что мы успешно авторизовались и видим кнопку оформить заказ
        order_button = WebDriverWait(driver, 5).until(EC.visibility_of_element_located(Locators.ORDER_BUTTON))
        assert order_button.is_displayed()
