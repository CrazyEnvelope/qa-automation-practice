from selenium.webdriver.chrome.webdriver import WebDriver
from selenium.webdriver.common.alert import Alert
from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webelement import WebElement
from selenium.webdriver.support.wait import WebDriverWait
import selenium.webdriver.support.expected_conditions as EC

class JavascriptAlertPage:
    def __init__(self,driver):
        self.driver: WebDriver = driver
        self.buttons = (By.CSS_SELECTOR, 'button')
        self.result = (By.ID, 'result')

    def navigate(self):
        self.driver.get('https://the-internet.herokuapp.com/javascript_alerts')

    def getAllButtons(self):
        WebDriverWait(self.driver,1000).until(EC.visibility_of_element_located(self.buttons))
        list_of_buttons: list[WebElement] = self.driver.find_elements(*self.buttons)
        return list_of_buttons

    def clickOnJSButton(self, indexButton):
        self.getAllButtons()[indexButton].click()

    def getAlertText(self):
        alert = Alert(self.driver)
        return alert.text

    def selectOptionAlert(self,option):
        alert = Alert(self.driver)
        if option == 'OK':
            alert.accept()
        if option == 'Cancel':
            alert.dismiss()

    def getResultText(self):
        result = self.driver.find_element(*self.result)
        return result.text

    def enterPrompt(self, message, option):
        alert = Alert(self.driver)
        alert.send_keys(message)
        if option == 'OK':
            alert.accept()
        if option == 'Cancel':
            alert.dismiss()
