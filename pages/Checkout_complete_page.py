from selenium.webdriver.common.by import By


class Checkout_Complete:
    def __init__(self, driver):
        self.driver = driver

    def is_success_message_displayed(self):
        return self.driver.find_element(By.CSS_SELECTOR, ".complete-header")
