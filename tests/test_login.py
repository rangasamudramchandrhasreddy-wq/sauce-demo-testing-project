from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage


DEMO_PASSWORD = "secret_sauce"


def test_standard_user_can_log_in(driver, base_url):
    login_page = LoginPage(driver, base_url)
    login_page.open()
    login_page.login("standard_user", DEMO_PASSWORD)

    inventory_page = InventoryPage(driver)
    assert inventory_page.wait_until_open().text == "Products"
    assert driver.current_url.endswith("/inventory.html")


def test_invalid_password_shows_error(driver, base_url):
    login_page = LoginPage(driver, base_url)
    login_page.open()
    login_page.login("standard_user", "not_the_password")

    assert "Username and password do not match" in login_page.error_message()


def test_locked_out_user_cannot_log_in(driver, base_url):
    login_page = LoginPage(driver, base_url)
    login_page.open()
    login_page.login("locked_out_user", DEMO_PASSWORD)

    assert "locked out" in login_page.error_message().lower()
