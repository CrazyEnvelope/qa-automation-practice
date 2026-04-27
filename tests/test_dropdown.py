from pages.dropdown_page import DropDownPage
import pytest

@pytest.mark.parametrize("indexOption",[0,1,2])
def test_selected_options(driver,indexOption):
    page = DropDownPage(driver)
    page.navigate()
    page.selectOption(indexOption)

    print(page.getListOfOptions()[1].text)
    print(page.checkIfOptionIsSelected(1))

    assert page.checkIfOptionIsSelected(indexOption)