from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from src.PageObject.Pages.HomePage import HomePage

TIMEOUT = 10

def wait_for_home_loaded(home_page, driver):
    wait = WebDriverWait(driver, TIMEOUT)
    wait.until(EC.visibility_of_element_located(home_page.BANNER))
    return wait

def select_country(home_page, wait, country):
    wait.until(EC.presence_of_element_located(home_page.COUNTRY_DROPDOWN))
    home_page.select_country_dropdown(country)

def assert_country(home_page, country):
    country_value = home_page.country_dropdown().get_attribute("value")
    assert country_value == country


def test_country_dropdown_1(driver):
    home_page = HomePage(driver)
    home_page.open()
    wait = wait_for_home_loaded(home_page, driver)
    select_country(home_page, wait, "india")
    assert_country(home_page, "india")

def test_country_dropdown_2(driver):
    home_page = HomePage(driver)
    home_page.open()
    wait = wait_for_home_loaded(home_page, driver)
    select_country(home_page, wait, "brazil")
    assert_country(home_page, "brazil")

def test_country_dropdown_3(driver):
    home_page = HomePage(driver)
    home_page.open()
    wait = wait_for_home_loaded(home_page, driver)
    select_country(home_page, wait, "japan")
    assert_country(home_page, "japan")

def test_country_dropdown_4(driver):
    home_page = HomePage(driver)
    home_page.open()
    wait = wait_for_home_loaded(home_page, driver)
    select_country(home_page, wait, "australia")
    assert_country(home_page, "australia")

def test_country_dropdown_5(driver):
    home_page = HomePage(driver)
    home_page.open()
    wait = wait_for_home_loaded(home_page, driver)
    select_country(home_page, wait, "china")
    assert_country(home_page, "china")