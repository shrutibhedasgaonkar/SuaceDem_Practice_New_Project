import pytest

from pages.CartPage import Cart
from pages.Checkout_Overview_page import Checkout_Overview
from pages.Checkout_complete_page import Checkout_Complete
from pages.LoginPage import Login


@pytest.mark.usefixtures("setup")
class Test_CheckoutComplete:
    def verify_success_message_displayed(self):
        login = Login(self.driver)
        login.enter_login_credentials("standard_user", "secret_sauce")

        inventory_page = login.click_on_login_button()
        highest_price, highest_price_product_name, product_element = inventory_page.find_highest_value_of_item()
        inventory_page.add_product_to_the_cart(product_element)
        inventory_page.click_on_cart_icon()

        cart_page = Cart(self.driver)
        cart_page.click_on_checkout_button()

        chk_overview = Checkout_Overview(self.driver)
        chk_overview.click_on_finish_button()
        checkout_finish = Checkout_Complete(self.driver)
        checkout_finish.is_success_message_displayed().is_displayed()

