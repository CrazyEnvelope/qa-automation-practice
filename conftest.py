import pytest
from selenium import webdriver
from webdriver_manager.chrome import  ChromeDriverManager


@pytest.fixture(scope='function')
def driver():
    service = webdriver.ChromeService(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service)
    driver.maximize_window()
    driver.get("https://the-internet.herokuapp.com/")
    yield driver
    driver.quit()

