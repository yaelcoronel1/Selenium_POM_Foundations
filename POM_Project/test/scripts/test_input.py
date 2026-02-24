from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from src.PageObject.Pages.HomePage import HomePage

TIMEOUT = 10

def wait_for_home_loaded(home_page, driver):
    wait = WebDriverWait(driver, TIMEOUT)
    wait.until(EC.visibility_of_element_located(home_page.BANNER))
    return wait

def send_keys_to_name_input(home_page, wait, name):
    wait.until(EC.presence_of_element_located(home_page.INPUT_NAME))
    home_page.send_name_keys(name)

def assert_input_value(home_page, value):
    name_input_value = home_page.name_input().get_attribute("value")
    assert name_input_value == value

def send_keys_to_email_input(home_page, wait, email):
    wait.until(EC.presence_of_element_located(home_page.INPUT_EMAIL))
    home_page.send_email_keys(email)

def assert_email_input_value(home_page, email):
    email_input_value = home_page.email_input().get_attribute("value")
    assert email_input_value == email

def send_keys_to_phone_input(home_page, wait, phone):
    wait.until(EC.presence_of_element_located(home_page.INPUT_PHONE))
    home_page.send_phone_keys(phone)

def assert_phone_input_value(home_page, phone):
    phone_input_value = home_page.phone_input().get_attribute("value")
    assert phone_input_value == phone


def test_name_input(driver):
    home_page = HomePage(driver)
    home_page.open()
    wait = wait_for_home_loaded(home_page, driver)
    send_keys_to_name_input(home_page, wait,  "Yasuda")
    assert_input_value(home_page, "Yasuda")

def test_email_input(driver):
    home_page = HomePage(driver)
    home_page.open()
    wait = wait_for_home_loaded(home_page, driver)
    send_keys_to_email_input(home_page, wait,"yasuda999@gmail.com")
    assert_email_input_value(home_page, "yasuda999@gmail.com")

def test_phone_input(driver):
    home_page = HomePage(driver)
    home_page.open()
    wait = wait_for_home_loaded(home_page, driver)
    send_keys_to_phone_input(home_page, wait, "999999999999")
    assert_phone_input_value(home_page, "999999999999") ##This input has a max digit limitation so this test is expected to fail