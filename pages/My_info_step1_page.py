from selenium.webdriver.common.by import By

from pages.Checkout_Overview_page import Checkout_Overview


class My_Info:
    def __init__(self, driver):
        self.driver = driver

    def verify_your_info_title(self):
       return self.driver.find_element(By.CSS_SELECTOR, ".title")

    def enter_form_details(self, first_name, last_name, postal_code):
        self.driver.find_element(By.CSS_SELECTOR, "#first-name").send_keys(first_name)
        self.driver.find_element(By.CSS_SELECTOR, "#last-name").send_keys(last_name)
        self.driver.find_element(By.CSS_SELECTOR, "#postal-code").send_keys(postal_code)

    def click_on_continue_button(self):
        self.driver.find_element(By.CSS_SELECTOR, "#continue").click()
        return Checkout_Overview(self.driver)




