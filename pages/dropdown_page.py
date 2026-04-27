from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.webdriver import WebDriver
from selenium.webdriver.remote.webelement import WebElement
from selenium.webdriver.support.wait import WebDriverWait
import selenium.webdriver.support.expected_conditions as EC

class DropDownPage:
    def __init__(self,driver):
        self.driver : WebDriver  = driver
        self.dropdown = (By.ID, 'dropdown')
        self.dropdown_options = (By.CSS_SELECTOR, 'option')

    def navigate(self):
        self.driver.get("https://the-internet.herokuapp.com/dropdown")

    def getListOfOptions(self):
        WebDriverWait(self.driver,1000).until(EC.visibility_of_element_located(self.dropdown_options))
        listOfOptions : list[WebElement] = self.driver.find_elements(*self.dropdown_options)
        return listOfOptions

    def selectOption(self,indexOption):
        options = self.getListOfOptions()
        if not options[indexOption].is_selected():
                    options[indexOption].click()

    def checkIfOptionIsSelected(self,indexOption):
        options = self.getListOfOptions()

        return options[indexOption].is_selected()


