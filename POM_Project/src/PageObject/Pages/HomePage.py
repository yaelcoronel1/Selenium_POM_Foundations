from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select

class HomePage:
    BASE_URL = "https://testautomationpractice.blogspot.com/"

    # ========== LOCATORS ==========
    BANNER = (By.CLASS_NAME, "title")
    APPLE_BANNER = (By.CLASS_NAME, "ac-ls-copy")
    HOME_LINK = (By.XPATH, '//*[@href="http://testautomationpractice.blogspot.com/"]')
    UDEMY_COURSES = (By.XPATH, '//*[@href="https://www.pavanonlinetrainings.com/p/udemy-courses.html"]')
    ONLINE_TRAINING = (By.XPATH, '//*[@href="https://www.pavanonlinetrainings.com/"]')
    BLOG = (By.XPATH, '//*[@href="https://www.pavantestingtools.com/"]')
    PLAYWRIGHT_PRACTICE = (By.XPATH, '//*[@href="https://testautomationpractice.blogspot.com/p/playwrightpractice.html"]')
    CONFIRMATION_ALERT_BTN = (By.ID, "confirmBtn")
    ALERT_TEXT = (By.ID, "demo")
    APPLE_LINK = (By.ID, "apple")
    INPUT_NAME = (By.XPATH, '//div[@class="form-group"]/input[1]')
    INPUT_EMAIL = (By.XPATH, '//div[@class="form-group"]/input[2]')
    INPUT_PHONE = (By.XPATH, '//div[@class="form-group"]/input[3]')
    COUNTRY_DROPDOWN = (By.XPATH, '//*[@id="country"]')
    DRAGGABLE = (By.ID, "draggable")
    DROPPABLE = (By.ID, "droppable")
    SUNDAY_CHECK = (By.ID, "sunday")
    CALENDAR = (By.ID, "datepicker")
    PICK_DATE_23 = (By.XPATH, '//*[@class="ui-state-default" and text()="23"]')

    # ========== INIT ==========
    def __init__(self, driver):
        self.driver = driver

    # ========== NAVIGATION ==========
    def open(self):
        self.driver.get(self.BASE_URL)

    # ========== GET ELEMENTS ==========
    def banner(self):
        return self.driver.find_element(*self.BANNER)

    def apple_banner(self):
        return self.driver.find_element(*self.APPLE_BANNER)

    def confirmation_alert_button(self):
        return self.driver.find_element(*self.CONFIRMATION_ALERT_BTN)

    def alert_text(self):
        return self.driver.find_element(*self.ALERT_TEXT)

    def apple_link(self):
        return self.driver.find_element(*self.APPLE_LINK)

    def name_input(self):
        return self.driver.find_element(*self.INPUT_NAME)

    def email_input(self):
        return self.driver.find_element(*self.INPUT_EMAIL)

    def phone_input(self):
        return self.driver.find_element(*self.INPUT_PHONE)

    def country_dropdown(self):
        return self.driver.find_element(*self.COUNTRY_DROPDOWN)

    def draggable(self):
        return self.driver.find_element(*self.DRAGGABLE)

    def droppable(self):
        return self.driver.find_element(*self.DROPPABLE)

    def sunday_checkbox(self):
        return self.driver.find_element(*self.SUNDAY_CHECK)

    def calendar_input(self):
        return self.driver.find_element(*self.CALENDAR)

    def pick_day_23(self):
        return self.driver.find_element(*self.PICK_DATE_23)

    # ========== ACTIONS ==========
    def click_confirmation_alert(self):
        self.confirmation_alert_button().click()

    def click_on_link(self):
        self.apple_link().click()

    def window_size(self, width, height):
        self.driver.set_window_size(width, height)

    def send_name_keys(self, name):
        self.name_input().send_keys(name)

    def send_email_keys(self, email):
        self.email_input().send_keys(email)

    def send_phone_keys(self, phone):
        self.phone_input().send_keys(phone)

    def select_country_dropdown(self, country):
        select = Select(self.country_dropdown())
        select.select_by_value(country)





