from selenium.webdriver.common.by import By # импорт класса By (помогает задавать критерии поиска элементов)

class Locators:
    ACCOUNT_BUTTON = (By.LINK_TEXT, 'Личный Кабинет') # кнопка Личный кабинет
    REG_LINK = (By.LINK_TEXT, 'Зарегистрироваться') # ссылка регистрации на странице Личный Кабинет
    NAME_INPUT = (By.XPATH, "//div[label[text()='Имя']]/input") # поле ввода имени
    EMAIL_INPUT = (By.XPATH, "//div[label[text()='Email']]/input") # поле ввода email
    PASSWORD_INPUT = (By.XPATH, "//div[label[text()='Пароль']]/input") # поле ввода пароля
    REG_BUTTON = (By.XPATH, "//button[text()='Зарегистрироваться']") # кнопка Зарегистрироваться на странице регистрации
    PASS_ERROR = (By.XPATH, "//*[text()='Некорректный пароль']") # ошибка некорректного пароля
    LOGIN_MAIN_BUTTON = (By.XPATH, "//button[text()='Войти в аккаунт']") # кнопка Войти в аккаунт на главной странице
    LOGIN_SUBMIT_BUTTON = (By.XPATH, '//button[text()="Войти"]') # кнопка Войти на странице логаута
    ORDER_BUTTON = (By.XPATH, '//button[text()="Оформить заказ"]') # кнопка оформления заказа
    LOGIN_LINK = (By.LINK_TEXT, 'Войти') # ссылка Войти из формы регистрации и восстановления пароля
    FORGOT_PASSWORD_LINK = (By.LINK_TEXT, 'Восстановить пароль') # ссылка Восстановить пароль из формы регистрации
    PROFILE_LINK = (By.LINK_TEXT, 'Профиль') # ссылка Профиль в личном кабинете
    CONSTRUCTOR_BUTTON = (By.LINK_TEXT, 'Конструктор') # кнопка Конструктор в шапке сайта
    CONSTRUCTOR_HEADER = (By.XPATH, '//*[text()="Соберите бургер"]') # заголовок формы Конструктора бургеров
    LOGO_BUTTON = (By.XPATH, '//*[contains(@class, "logo")]') # лого
    LOGOUT_BUTTON = (By.XPATH, '//button[text()="Выход"]') # кнопка Выход из аккаунта
    TAB_BUNS = (By.XPATH, '//div[span[text()="Булки"]]') # вкладка Булки в конструкторе
    TAB_SAUCES = (By.XPATH, '//div[span[text()="Соусы"]]') # вкладка Соусы в конструкторе
    TAB_FILLINGS = (By.XPATH, '//div[span[text()="Начинки"]]') # вкладка Начинки в конструкторе
    