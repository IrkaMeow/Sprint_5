import pytest
from data import Data
from locators import Locators
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class TestConstructorSections:
    # создадим параметризацию на три вкладки
    @pytest.mark.parametrize('tab_locator', [
        Locators.TAB_BUNS,
        Locators.TAB_SAUCES,
        Locators.TAB_FILLINGS
    ])
    def test_constructor_tab_switching(self, driver, tab_locator):
        driver.get(Data.MAIN_URL)

        # если в табе выбраны булки, переходим на др вкладку
        if tab_locator == Locators.TAB_BUNS:
            tab_sauces = WebDriverWait(driver, 5).until(EC.visibility_of_element_located(Locators.TAB_SAUCES))
            tab_sauces.click()

        # выбираем таргетную вкладку
        chosen_tab = WebDriverWait(driver, 5).until(EC.visibility_of_element_located(tab_locator))
        chosen_tab.click()

        # ждем, пока поменяется класс 
        WebDriverWait(driver,5).until(lambda x: 'current' in chosen_tab.get_attribute('class'))
        assert "current" in chosen_tab.get_attribute('class')
            