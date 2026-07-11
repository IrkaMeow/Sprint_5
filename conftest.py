import pytest
from data import Data
from locators import Locators
import helpers # импортируем генератор email и пароля
from selenium import webdriver
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# запускает браузер и закрывает его
@pytest.fixture()
def driver():
    driver = webdriver.Chrome()

    yield driver

    driver.quit()

# регистрация пользователя
@pytest.fixture()
def registration_user(driver):
    driver.get(Data.MAIN_URL)
    # заходим в личный кабинет 
    WebDriverWait(driver, 5).until(EC.visibility_of_element_located(Locators.ACCOUNT_BUTTON)).click()
    WebDriverWait(driver, 5).until(EC.visibility_of_element_located(Locators.REG_LINK)).click()

    # генерируем уникальные email и пароль
    unique_email = helpers.generate_email()
    unique_password = helpers.generate_password(8) # избегаем ошибку граничных значений

    # заполняем поля для регистрации и нажимаем кнопку
    WebDriverWait(driver, 5).until(EC.visibility_of_element_located(Locators.NAME_INPUT)).send_keys('Meow')
    WebDriverWait(driver, 5).until(EC.visibility_of_element_located(Locators.EMAIL_INPUT)).send_keys(unique_email)
    WebDriverWait(driver, 5).until(EC.visibility_of_element_located(Locators.PASSWORD_INPUT)).send_keys(unique_password)
    WebDriverWait(driver, 5).until(EC.visibility_of_element_located(Locators.REG_BUTTON)).click()

    # проверяем, что мы успешно перешли на главную страницу после регистрации
    WebDriverWait(driver, 5).until(EC.url_contains("/login"))
    return {'email': unique_email, 'password': unique_password}

# авторизация пользователя
@pytest.fixture()
def login_user(driver, registration_user):
    # используем функцию, чтобы запускать фикстуру когда нам нужно
    def _login():
        # забираем данные пользователя
        email = registration_user["email"]
        password = registration_user["password"]
        # ждем перехода на страницу авторизации
        WebDriverWait(driver, 5).until(EC.url_contains(Data.LOGIN_URL))

        # заполняем поля и нажимаем войти
        email_input = WebDriverWait(driver, 5).until(EC.visibility_of_element_located(Locators.EMAIL_INPUT))
        email_input.send_keys(email)
        password_input = WebDriverWait(driver, 5).until(EC.visibility_of_element_located(Locators.PASSWORD_INPUT))
        password_input.send_keys(password)

        # кликаем на кнопку Войти
        login_submit_button = WebDriverWait(driver, 5).until(EC.visibility_of_element_located(Locators.LOGIN_SUBMIT_BUTTON))
        login_submit_button.click()

    # возвращаем функцию
    return _login

# переключает таб со стартовых булок
@pytest.fixture()
def reset_tab_focus(driver):
    def _reset(tab_locator): # передаем локатор внутрь функции
        # если в табе выбраны булки, переходим на др вкладку
        if tab_locator == Locators.TAB_BUNS:
            tab_sauces = WebDriverWait(driver, 5).until(EC.visibility_of_element_located(Locators.TAB_SAUCES))
            tab_sauces.click()

    # возвращаем функцию
    return _reset


