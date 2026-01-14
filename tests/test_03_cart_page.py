import pytest

from pages.CartPage import Cart
from pages.LoginPage import Login


@pytest.mark.usefixtures("setup")
class Test_Cart:
    def test_verify_product_name_in_cart(self):
        login = Login(self.driver)
        login.enter_login_credentials("standard_user", "secret_sauce")

        inventory_page = login.click_on_login_button()
        highest_price, highest_price_product_name, product_element =inventory_page.find_highest_value_of_item()
        inventory_page.add_product_to_the_cart(product_element)
        inventory_page.click_on_cart_icon()

        cart_page = Cart(self.driver)
        cart_page.is_product_in_cart_displayed().is_displayed()
        product_name_in_cart = cart_page.is_product_in_cart_displayed().text
        expected_price = 49.99
        expected_product = "Sauce Labs Fleece Jacket"
        assert expected_product == product_name_in_cart
        print("I have done changes here to learn github")
        print("I have created new branch added as Shruti Changes")

        cart_page.click_on_checkout_button()









