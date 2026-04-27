from pages.javascript_alerts_page import JavascriptAlertPage
import pytest

@pytest.mark.parametrize("indexButton",[0,1,2])
def test_js_alert_messages(driver, indexButton):
    page = JavascriptAlertPage(driver)
    page.navigate()
    page.clickOnJSButton(indexButton)

    alertsMessages = ['I am a JS Alert','I am a JS Confirm','I am a JS prompt']

    assert alertsMessages[indexButton] in page.getAlertText()

@pytest.mark.parametrize('testCaseIndex', [0,1,2,3,4])
def test_sumbit_and_dismiss_alerts(driver,testCaseIndex):
    testsCases =[
        [0, 'OK', 'You successfully clicked an alert'],
        [1, 'OK', 'You clicked: Ok'],
        [1, 'Cancel', 'You clicked: Cancel'],
        [2, 'OK', 'You entered:'],
        [2, 'Cancel', 'You entered: null']
    ]
    page = JavascriptAlertPage(driver)
    page.navigate()

    testCase = testsCases[testCaseIndex]
    page.clickOnJSButton(testCase[0])
    page.selectOptionAlert(testCase[1])

    assert testCase[2] in page.getResultText()

@pytest.mark.parametrize('testCaseIndex', [0,1])
def test_prompt_alert(driver, testCaseIndex):
    testsCases = [
        [2,"Hello!", "OK", "Hello!"],
        [2,"Hello!", "Cancel", "You entered: null"]
    ]

    page = JavascriptAlertPage(driver)
    page.navigate()

    testCase = testsCases[testCaseIndex]
    page.clickOnJSButton(testCase[0])
    page.enterPrompt(testCase[1], testCase[2])

    assert testCase[3] in page.getResultText()