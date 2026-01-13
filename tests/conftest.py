import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from utilities import read_configurations


@pytest.fixture(scope="function")
def setup(request):
    browser = read_configurations.read_config("Basic Info", "browser")
    if browser == "chrome":

        """Initialize Chrome WebDriver with custom options and open SauceDemo site."""
        chrome_options = Options()
        chrome_options.add_experimental_option("prefs", {
            "credentials_enable_service": False,
            "profile.password_manager_enabled": False,
            "profile.password_manager_leak_detection": False

        })

        chrome_options.add_argument("--disable-notifications")
        chrome_options.add_argument("--disable-save-password-bubble")
        chrome_options.add_argument("--disable-infobars")

        driver = webdriver.Chrome(options=chrome_options)

    if browser == "firefox":
        driver = webdriver.Firefox()

    if browser == "edge":
        driver = webdriver.Edge()

    driver.maximize_window()


    url = read_configurations.read_config("Basic Info", "url")
    driver.get(url)
    request.cls.driver = driver

    yield driver

    driver.quit()







