import pytest

from pages.add_remove_elements import AddRemoveElements

@pytest.mark.parametrize("NUM_OF_ELEMENTS",[10,20,50])
def test_add_number_of_elements(driver,NUM_OF_ELEMENTS):
    NUMBER_OF_ELEMENTS = NUM_OF_ELEMENTS
    addRemoveElementsPage = AddRemoveElements(driver)
    addRemoveElementsPage.navigate()

    for i in range(NUMBER_OF_ELEMENTS):
        addRemoveElementsPage.pressButton()

    assert NUMBER_OF_ELEMENTS==addRemoveElementsPage.getNumberOfElements()

def test_delete_all_elements(driver):
    NUMBER_OF_ELEMENTS = 10
    addRemoveElementsPage = AddRemoveElements(driver)
    addRemoveElementsPage.navigate()

    for i in range(NUMBER_OF_ELEMENTS):
        addRemoveElementsPage.pressButton()

    addRemoveElementsPage.deleteButtons()

    assert addRemoveElementsPage.getNumberOfElements() == 0