from selenium.webdriver.common.by import By

from pages.My_info_step1_page import My_Info


class Cart:
    def __init__(self, driver):
        self.driver = driver

    def is_your_cart_displayed(self):
        return self.driver.find_element(By.CSS_SELECTOR, ".title")


    def is_product_in_cart_displayed(self):
        return self.driver.find_element(By.CSS_SELECTOR, ".inventory_item_name")

    def get_the_product_name_in_cart(self):
        return self.driver.find_element(By.CSS_SELECTOR, ".inventory_item_name").text

    def click_on_checkout_button(self):
        self.driver.find_element(By.CSS_SELECTOR, "#checkout").click()
        return My_Info(self.driver)
