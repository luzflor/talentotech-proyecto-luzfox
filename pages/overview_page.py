from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

class OverviewPage():

    _BUTTON_FINISH = (By.NAME, "finish")

    def __init__(self,driver):
        self.driver = driver 
        self.wait = WebDriverWait(driver,10)
    
    def hacer_click_button_finish(self):
        self.driver.find_element(*self._BUTTON_FINISH).click()
        return self 
    
        