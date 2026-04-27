# QA Automation Practice

This project combines two frameworks: Selenium and pytest. It tests various functionalities of web elements from the following webpage: https://the-internet.herokuapp.com


## 🛠️ Technologies

- Python 3.10
- Selenium
- pytest
- webdriver-manager
- pytest-html
- pytest-xdist


## ⚙️ Installation
Make sure you have all the required packages installed as mentioned in requirements.txt. Download the project as a zip file or clone it using the following command:

```bash
  git clone https://github.com/CrazyEnvelope/qa-automation-practice.git
```
    

## 🚀 Running Tests

To run the tests, use the following command:

```bash
  pytest
```
A report file will be generated in the "reports" folder after a few minutes in .html format.


## 📁 Documentation

The project contains several folders that come with various functionalities as follows:

- **Pages** contains all the basic links and functionalities of some pages:
    - **add_remove_elements** - contains the link to the "Add Element" and the functionality of pressing it. Also it contains the functionality of deleting all the elements stored into a list added by that button.
    - **checkbox_page** - contains the functionalities of checking and unchecking the checkboxes.
    - **dropdown_page** - contains the functionalities of selecting the option and checking if the option is selected.
    - **javascript_alerts_page** - contains the functionalities of activating the alerts by pressing the dedicated buttons, getting their message, and getting the result of the text based on the input given by the user.
    - **login_page** - contains the functionalities to enter the username and password, to log in and to get the message depending on the result.

- **Tests** contains all the tests for testing the functionalities of the basic elements of a page:
    - **test_add_remove_elements** - tests if adding a certain number of elements and deleting them works. Also it tests if all the elements are deleted.
    - **test_checkboxes** - tests if all the checkboxes can be selected or not.
    - **test_dropdown** - tests if the user decision corresponds with the correct selected option.
    - **test_js_alert** - tests all the functionalities of an alert like the message given by the alert, the input taken from the user such as the submit and dismiss decision or input from the prompt. Also it tests if the result correlates with all the inputs.
    - **test_login** - tests if a valid or invalid login can happen based on wrong username or wrong password. Also it tests if the message correlates with the result.
