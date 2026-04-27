from pages.login_page import LoginPage


def test_valid_login(driver):
    USERNAME = 'tomsmith'
    PASSWORD = 'SuperSecretPassword!'
    loginPage = LoginPage(driver)
    loginPage.navigate()
    loginPage.enterUsername(USERNAME)
    loginPage.enterPassword(PASSWORD)
    loginPage.pressButton()

    assert 'You logged into a secure area!' in loginPage.getMessage()

def test_invalid_username(driver):
    USERNAME = 'tom'
    PASSWORD = 'SuperSecretPassword!'
    loginPage = LoginPage(driver)
    loginPage.navigate()
    loginPage.enterUsername(USERNAME)
    loginPage.enterPassword(PASSWORD)
    loginPage.pressButton()

    assert 'Your username is invalid!' in loginPage.getMessage()


def test_invalid_password(driver):
    USERNAME = 'tomsmith'
    PASSWORD = 'SuperSecret'
    loginPage = LoginPage(driver)
    loginPage.navigate()
    loginPage.enterUsername(USERNAME)
    loginPage.enterPassword(PASSWORD)
    loginPage.pressButton()

    assert 'Your password is invalid!' in loginPage.getMessage()
