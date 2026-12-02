from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage


def test_user_can_complete_checkout(driver, base_url):
    login_page = LoginPage(driver, base_url)
    login_page.open()
    login_page.login("standard_user", "secret_sauce")

    inventory_page = InventoryPage(driver)
    inventory_page.wait_until_open()
    inventory_page.add_product("Sauce Labs Backpack")
    inventory_page.open_cart()

    cart_page = CartPage(driver)
    cart_page.wait_until_open()
    cart_page.start_checkout()

    checkout_page = CheckoutPage(driver)
    checkout_page.enter_customer_details("Test", "Customer", "12345")
    assert driver.current_url.endswith("/checkout-step-two.html")
    checkout_page.finish_order()

    assert checkout_page.confirmation_message() == "Thank you for your order!"
