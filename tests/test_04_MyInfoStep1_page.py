import pytest

from pages.CartPage import Cart
from pages.LoginPage import Login
from pages.My_info_step1_page import My_Info

@pytest.mark.usefixtures("setup")
class Test_MyInfo_StepOne_Checkout:
    def test_verify_step_one_page_is_displayed(self):
        login = Login(self.driver)
        login.enter_login_credentials("standard_user", "secret_sauce")

        inventory_page = login.click_on_login_button()
        highest_price, highest_price_product_name, product_element =inventory_page.find_highest_value_of_item()
        inventory_page.add_product_to_the_cart(product_element)
        inventory_page.click_on_cart_icon()

        cart_page = Cart(self.driver)
        cart_page.click_on_checkout_button()

        my_info = My_Info(self.driver)
        assert my_info.verify_your_info_title().is_displayed()

    def test_verify_enter_checkout_form_details(self):
        login = Login(self.driver)
        login.enter_login_credentials("standard_user", "secret_sauce")

        inventory_page = login.click_on_login_button()
        highest_price, highest_price_product_name, product_element =inventory_page.find_highest_value_of_item()
        inventory_page.add_product_to_the_cart(product_element)
        inventory_page.click_on_cart_icon()

        cart_page = Cart(self.driver)
        cart_page.click_on_checkout_button()

        my_info = My_Info(self.driver)
        my_info.enter_form_details("TestFirst", "TestLast", "323456")
        checkout_overview = my_info.click_on_continue_button()

