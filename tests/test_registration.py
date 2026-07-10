import pytest
import helpers # импортируем генератор, чтобы проверить пограничные значения
from data import Data
from locators import Locators
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class TestRegistration:
    # проверяем успешную регистрацию
    @pytest.mark.parametrize('password_length', [6, 7])
    def test_successful_registration(self, driver, password_length):
        driver.get(Data.MAIN_URL)

        # заходим в личный кабинет 
        account_button = WebDriverWait(driver, 5).until(EC.visibility_of_element_located(Locators.ACCOUNT_BUTTON))
        account_button.click()
        reg_link = WebDriverWait(driver, 5).until(EC.visibility_of_element_located(Locators.REG_LINK))
        reg_link.click()
        # проверяем, что мы на странице регистрации
        WebDriverWait(driver, 5).until(EC.url_contains('/register'))
        assert driver.current_url == Data.REGISTRATION_URL

        # генерируем уникальные email и пароль
        unique_email = helpers.generate_email()
        unique_password = helpers.generate_password(password_length)

        # заполняем поля для регистрации и нажимаем кнопку
        name_input = WebDriverWait(driver, 5).until(EC.visibility_of_element_located(Locators.NAME_INPUT))
        name_input.send_keys('Meow')
        email_input = WebDriverWait(driver, 5).until(EC.visibility_of_element_located(Locators.EMAIL_INPUT))
        email_input.send_keys(unique_email)
        password_input = WebDriverWait(driver, 5).until(EC.visibility_of_element_located(Locators.PASSWORD_INPUT))
        password_input.send_keys(unique_password)
        reg_button = WebDriverWait(driver, 5).until(EC.visibility_of_element_located(Locators.REG_BUTTON))
        reg_button.click()

        # проверяем, что мы успешно перешли на страницу логаута после регистрации
        WebDriverWait(driver, 5).until(EC.url_contains("/login"))
        assert driver.current_url == Data.LOGIN_URL

    # проверяем ошибку для некорректного пароля
    @pytest.mark.parametrize('password_length', [1, 4, 5])
    def test_registration_with_short_password_shows_error(self, driver, password_length):
        driver.get(Data.MAIN_URL)

        # заходим в личный кабинет 
        account_button = WebDriverWait(driver, 5).until(EC.visibility_of_element_located(Locators.ACCOUNT_BUTTON))
        account_button.click()
        reg_link = WebDriverWait(driver, 5).until(EC.visibility_of_element_located(Locators.REG_LINK))
        reg_link.click()
        # проверяем, что мы на странице регистрации
        WebDriverWait(driver, 5).until(EC.url_contains('/register'))
        assert driver.current_url == Data.REGISTRATION_URL

        # генерируем уникальные email и пароль
        unique_email = helpers.generate_email()
        unique_password = helpers.generate_password(password_length) # генерируем пароль из 5 символов

        # заполняем поля для регистрации и нажимаем кнопку
        name_input = WebDriverWait(driver, 5).until(EC.visibility_of_element_located(Locators.NAME_INPUT))
        name_input.send_keys('Meow')
        email_input = WebDriverWait(driver, 5).until(EC.visibility_of_element_located(Locators.EMAIL_INPUT))
        email_input.send_keys(unique_email)
        password_input = WebDriverWait(driver, 5).until(EC.visibility_of_element_located(Locators.PASSWORD_INPUT))
        password_input.send_keys(unique_password)
        reg_button = WebDriverWait(driver, 5).until(EC.visibility_of_element_located(Locators.REG_BUTTON))
        reg_button.click()

        # проверяем наличие ошибки
        pass_error = WebDriverWait(driver, 5).until(EC.visibility_of_element_located(Locators.PASS_ERROR))
        assert pass_error.text == 'Некорректный пароль'
        
