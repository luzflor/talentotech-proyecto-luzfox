from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

class CheckoutCompletePage:
    
    _COMPLETE_HEADER = (By.CLASS_NAME, "complete-header")
    _COMPLETE_TEXT = (By.CLASS_NAME, "complete-text")
    _BUTTON_BACKHOME = (By.ID, "back-to-products")


    def __init__(self,driver):
        self.driver = driver 
        self.wait = WebDriverWait(driver,10)


    def get_header_text(self):
        return self.driver.find_element(*self._COMPLETE_HEADER).text

    def get_complete_text(self):
        return self.driver.find_element(*self._COMPLETE_TEXT).text       


    def hacer_click_button_backhome(self):
        self.driver.find_element(*self._BUTTON_BACKHOME).click()
        return self    


  