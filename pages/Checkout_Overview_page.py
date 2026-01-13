from selenium.webdriver.common.by import By

from pages.Checkout_complete_page import Checkout_Complete


class Checkout_Overview:
    def __init__(self, driver):
        self.driver = driver

    def verify_checkout_overview_is_displayed(self):
        return self.driver.find_element(By.CSS_SELECTOR, ".title")

    def verify_product_name_overview(self):
        products_in_cart = self.driver.find_elements(By.CSS_SELECTOR, ".cart_item")
        product_name = None

        for product in products_in_cart:
            product_name = product.find_element(By.CSS_SELECTOR, ".inventory_item_name")
        return product_name

    def verify_product_price_overview(self):
        raw_price = self.driver.find_element(By.CSS_SELECTOR, ".summary_subtotal_label").text
        product_price = raw_price.strip("$")
        return product_price

    def click_on_finish_button(self):
        self.driver.find_element(By.CSS_SELECTOR, "#finish").click()
        return Checkout_Complete(self.driver)

