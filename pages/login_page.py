from selenium.webdriver.common.by import  By
from selenium.webdriver.remote.webelement import WebElement
from selenium.webdriver.chrome.webdriver import WebDriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class LoginPage:
    def __init__(self,  driver):
        self.driver : WebDriver = driver
        self.username = (By.XPATH, '//*[@id="username"]')
        self.password = (By.XPATH, '//*[@id="password"]')
        self.loginButton = (By.XPATH, '//*[@id="login"]/button')
        self.message = (By.XPATH, '//*[@id="flash"]')

    def navigate(self):
        self.driver.get('https://the-internet.herokuapp.com/login')

    def enterUsername(self,input):
        element: WebElement = self.driver.find_element(*self.username)
        element.clear()
        element.send_keys(input)

    def enterPassword(self,input):
        element: WebElement = self.driver.find_element(*self.password)
        element.clear()
        element.send_keys(input)

    def pressButton(self):
        element: WebElement = self.driver.find_element(*self.loginButton)
        element.click()

    def getMessage(self):
        WebDriverWait(self.driver, 20).until(
            EC.visibility_of_element_located(self.message)
        )
        element: WebElement = self.driver.find_element(*self.message)
        return element.text