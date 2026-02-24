from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from src.PageObject.Pages.HomePage import HomePage

TIMEOUT = 10


def wait_for_home_loaded(home_page, driver):
    wait = WebDriverWait(driver, TIMEOUT)
    wait.until(EC.visibility_of_element_located(home_page.BANNER))
    return wait


def click_on_link_and_wait_banner(home_page, wait):
    home_page.click_on_link()
    wait.until(EC.visibility_of_element_located(home_page.APPLE_BANNER))


def validate_banner_text(home_page, expected_text):
    apple_banner = home_page.apple_banner()
    assert apple_banner.text == expected_text


def set_window_size(home_page, width, height):
    home_page.window_size(width, height)


def test_apple_link(driver):
    home_page = HomePage(driver)
    home_page.open()
    wait = wait_for_home_loaded(home_page, driver)
    click_on_link_and_wait_banner(home_page, wait)
    validate_banner_text(home_page,"Elige otro país o región para ver contenido específico según tu ubicación y comprar online.") #This text is subjected to change between different countries and languages, therefore this test might fail
    set_window_size(home_page, 1920, 1080)