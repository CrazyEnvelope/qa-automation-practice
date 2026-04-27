from pages.checkbx_page import CheckBoxPage


def test_checkAllCheckbox(driver):
    checkBoxPage = CheckBoxPage(driver)
    checkBoxPage.navigate()
    checkBoxPage.checkAllCheckbox()

    assert checkBoxPage.areAllChecked()

def test_uncheckAllCheckBox(driver):
    checkBoxPage = CheckBoxPage(driver)
    checkBoxPage.navigate()
    checkBoxPage.checkAllCheckbox()
    checkBoxPage.uncheckAllCheckbox()

    assert not checkBoxPage.areAllChecked()
