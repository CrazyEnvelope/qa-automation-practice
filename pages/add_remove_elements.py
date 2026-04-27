from selenium.webdriver.remote.webelement import WebElement
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class AddRemoveElements:
    def __init__(self,driver):
        self.driver: WebElement = driver
        self.add_button = (By.XPATH, '//*[@id="content"]/div/button')
        self.remove_button = (By.CLASS_NAME, 'added-manually')

    def navigate(self):
        self.driver.get('https://the-internet.herokuapp.com/add_remove_elements/')

    def pressButton(self):
        button : WebElement = self.driver.find_element(*self.add_button)
        WebDriverWait(self.driver, 2000).until(EC.visibility_of_element_located(self.add_button))
        button.click()

    def getListOfElements(self):
        list_remove_buttons: list[WebElement] = self.driver.find_elements(*self.remove_button)
        return list_remove_buttons

    def getNumberOfElements(self):
        return len(self.getListOfElements())

    def deleteButtons(self):
        for button in self.getListOfElements():
            button.click()


