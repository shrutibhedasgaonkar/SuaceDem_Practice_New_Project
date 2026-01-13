from selenium.webdriver.common.by import By

from pages.CartPage import Cart


class Inventory:
    def __init__(self, driver):
        self.driver = driver

    inventory_page_title_element = (By.CSS_SELECTOR, ".title")
    product_list_element = (By.CSS_SELECTOR, ".inventory_item")
    item_name_element = (By.CSS_SELECTOR, ".inventory_item_name")
    raw_item_price_element = (By.CSS_SELECTOR, ".inventory_item_price")
    add_to_cart_button_element = (By.TAG_NAME, "button")
    click_on_cart_icon_element = (By.CSS_SELECTOR, ".shopping_cart_link")


    def verify_page_title_displayed(self):
        return self.driver.find_element(*self.inventory_page_title_element).is_displayed()


    def find_highest_value_of_item(self):
        highest_price = 0.0
        highest_price_product_name = None
        product_list = self.driver.find_elements(*self.product_list_element)

        for product in product_list:
            item_name = product.find_element(*self.item_name_element).text
            raw_item_price = product.find_element(*self.raw_item_price_element).text
            item_price = float(raw_item_price.strip("$"))

            if item_price > highest_price:
                highest_price = item_price
                highest_price_product_name = item_name
                highest_product_element = product
        return highest_price, highest_price_product_name, highest_product_element


    def add_product_to_the_cart(self, product):
        product.find_element(*self.add_to_cart_button_element).click()


    def click_on_cart_icon(self):
        self.driver.find_element(*self.click_on_cart_icon_element).click()
        return Cart(self.driver)



