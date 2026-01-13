import pytest

from pages.CartPage import Cart
from pages.LoginPage import Login


@pytest.mark.usefixtures("setup")
class Test_Inventory:
    def test_verify_highest_product_name_and_value(self):
        login = Login(self.driver)
        login.enter_login_credentials("standard_user", "secret_sauce")

        inventory_page = login.click_on_login_button()
        highest_price, highest_price_product_name, product_element =inventory_page.find_highest_value_of_item()
        expected_price = 49.99
        expected_product = "Sauce Labs Fleece Jacket"

        assert expected_price == highest_price, (f"Highest price of the product is mismatched. "
                                                 f"Expected price is {expected_price} but got {highest_price}")

        assert expected_product == highest_price_product_name, (f"Highest priced product mismatch. "
                                                                f"Expected product is {expected_product} but got {highest_price_product_name}")

        print(f"Highest price is ${highest_price} and product name is {highest_price_product_name}")

        inventory_page.add_product_to_the_cart(product_element)
        inventory_page.click_on_cart_icon()

        cart_page = Cart(self.driver)
        product_in_cart = cart_page.get_the_product_name_in_cart()

        assert cart_page.is_your_cart_displayed().is_displayed()
        assert "Your Cart" in cart_page.is_your_cart_displayed().text
        print(f"Title of page is {cart_page.is_your_cart_displayed().text}")

        assert product_in_cart == highest_price_product_name
        print(f"Product in cart is {product_in_cart}")


