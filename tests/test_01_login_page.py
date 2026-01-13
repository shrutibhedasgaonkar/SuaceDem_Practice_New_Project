import pytest

from pages.LoginPage import Login

@pytest.mark.usefixtures("setup")
class Test_Login:
    def test_verify_login_with_valid_credential(self):
        login = Login(self.driver)
        login.enter_login_credentials("standard_user", "secret_sauce")
        inventory_page = login.click_on_login_button()

        assert inventory_page.verify_page_title_displayed()


    def test_verify_login_with_invalid_credential(self):
        login = Login(self.driver)
        login.enter_login_credentials("standard_user1", "secret_sauce")
        login.click_on_login_button()
        message = login.invalid_credential_error()
        assert message.is_displayed()
        assert "Epic sadface: Username and password do not match any user in this service" in message.text



