import pytest
from selenium.webdriver.common.by import By
from pages.InventoryPage import Inventory

class Login:
    def __init__(self, driver):
        self.driver = driver

    username_element = (By.CSS_SELECTOR, "#user-name")
    password_element = (By.CSS_SELECTOR, "#password")
    login_button_element = (By.CSS_SELECTOR, "#login-button")
    invalid_cred_message_element = (By.CSS_SELECTOR, ".error h3")

    def enter_username_field(self, username):
        username_field = self.driver.find_element(*self.username_element)
        username_field.clear()
        username_field.send_keys(username)

    def enter_password_field(self, password):
        password_field = self.driver.find_element(*self.password_element)
        password_field.clear()
        password_field.send_keys(password)

    def click_on_login_button(self):
        self.driver.find_element(*self.login_button_element).click()
        return Inventory(self.driver)

    def invalid_credential_error(self):
        return self.driver.find_element(*self.invalid_cred_message_element)


    def enter_login_credentials(self, username, password):
        self.enter_username_field(username)
        self.enter_password_field(password)