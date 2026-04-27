from selenium.webdriver.remote.webelement import WebElement
from selenium.webdriver.common.by import By
import selenium.webdriver.support.expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait


class CheckBoxPage:
    def __init__(self,driver):
        self.driver : WebElement = driver
        self.checkboxes = (By.CSS_SELECTOR, 'input')

    def navigate(self):
        self.driver.get('https://the-internet.herokuapp.com/checkboxes')

    def getAllCheckboxes(self):
        WebDriverWait(self.driver, 200).until(EC.visibility_of_element_located(self.checkboxes))
        list_of_checboxes : list[WebElement] = self.driver.find_elements(*self.checkboxes)
        return list_of_checboxes

    def getTheNumberOfCheckboxes(self):
        return len(self.getAllCheckboxes())

    def checkAllCheckbox(self):
        for checkbox in self.getAllCheckboxes():
            if not checkbox.is_selected():
                checkbox.click()

    def uncheckAllCheckbox(self):
        for checkbox in self.getAllCheckboxes():
            if checkbox.is_selected():
                checkbox.click()

    def areAllChecked(self):
        isChecked = True
        for checkbox in self.getAllCheckboxes():
            if not checkbox.is_selected():
                isChecked = False

        return isChecked

