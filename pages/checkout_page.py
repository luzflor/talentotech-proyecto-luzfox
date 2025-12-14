from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time


class CheckoutPage:

    _INPUT_FIRST_NAME = (By.ID, "first-name")
    _INPUT_LAST_NAME = (By.ID, "last-name")
    _INPUT_POSTAL_CODE = (By.ID, "postal-code")
    _BUTTON_CONTINUE = (By.ID, "continue")

    def __init__(self,driver):
        self.driver = driver 
        self.wait = WebDriverWait(driver,10)

    def completar_nombre(self,nombre):
        input = self.wait.until(EC.visibility_of_element_located(self._INPUT_FIRST_NAME))
        input.clear()
        input.send_keys(nombre)
        return self
    
    def completar_apellido(self,apellido):
        input = self.driver.find_element(*self._INPUT_LAST_NAME)
        input.clear()
        input.send_keys(apellido)
        return self
    
    def completar_codigo_postal(self,codigo_postal):
        input = self.driver.find_element(*self._INPUT_POSTAL_CODE)
        input.clear()
        input.send_keys(codigo_postal)
        return self
    
    def hacer_click_button_continuar(self):
        self.driver.find_element(*self._BUTTON_CONTINUE).click()
        return self
    
    def completar_checkout_form(self,nombre,apellido,codigo_postal):
        self.completar_nombre(nombre)
        self.completar_apellido(apellido)
        self.completar_codigo_postal(codigo_postal)
        time.sleep(1)
        self.hacer_click_button_continuar()
        return self