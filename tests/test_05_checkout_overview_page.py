import pytest

from pages.CartPage import Cart
from pages.Checkout_Overview_page import Checkout_Overview
from pages.LoginPage import Login


@pytest.mark.usefixtures("setup")
class Test_Checkout_Overview:
    def verify_product_in_cart(self):

        login = Login(self.driver)
        login.enter_login_credentials("standard_user", "secret_sauce")

        inventory_page = login.click_on_login_button()
        highest_price, highest_price_product_name, product_element =inventory_page.find_highest_value_of_item()
        inventory_page.add_product_to_the_cart(product_element)
        inventory_page.click_on_cart_icon()

        cart_page = Cart(self.driver)
        cart_page.click_on_checkout_button()

        chk_overview = Checkout_Overview(self.driver)
        chk_overview.verify_checkout_overview_is_displayed().is_displayed()
        product_name_overview = chk_overview.verify_product_name_overview().text

        cart_page = Cart(self.driver)
        product_name_in_cart = cart_page.is_product_in_cart_displayed().text
        assert product_name_in_cart == product_name_overview
        print(f"Product in Checkout Overview is {product_name_overview}")
        print(f"Product in Cart is {product_name_in_cart}")

        expected_price = 49.99
        assert expected_price == chk_overview.verify_product_price_overview()

        chk_overview.click_on_finish_button()



