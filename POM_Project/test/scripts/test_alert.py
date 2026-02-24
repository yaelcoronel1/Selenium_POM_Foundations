from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from src.PageObject.Pages.HomePage import HomePage

TIMEOUT = 10


def wait_for_home_loaded(home_page, driver):
    wait = WebDriverWait(driver, TIMEOUT)
    wait.until(EC.visibility_of_element_located(home_page.BANNER))
    return wait


def trigger_confirmation_alert(home_page, driver, wait):
    home_page.click_confirmation_alert()
    wait.until(EC.alert_is_present())
    return driver.switch_to.alert


def validate_alert_text(home_page, wait, expected_text):
    alert_text = wait.until(EC.visibility_of_element_located(home_page.ALERT_TEXT))
    assert alert_text.text == expected_text


def test_alert_confirm(driver):
    home_page = HomePage(driver)
    home_page.open()
    wait = wait_for_home_loaded(home_page, driver)
    alert = trigger_confirmation_alert(home_page, driver, wait)
    alert.accept()
    validate_alert_text(home_page, wait, "You pressed OK!")


def test_alert_cancel(driver):
    home_page = HomePage(driver)
    home_page.open()
    wait = wait_for_home_loaded(home_page, driver)
    alert = trigger_confirmation_alert(home_page, driver, wait)
    alert.dismiss()
    validate_alert_text(home_page, wait, "You pressed Cancel!")