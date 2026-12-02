from pages.cart_page import CartPage
from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage


def test_user_can_add_and_remove_product_from_cart(driver, base_url):
    login_page = LoginPage(driver, base_url)
    login_page.open()
    login_page.login("standard_user", "secret_sauce")

    inventory_page = InventoryPage(driver)
    inventory_page.wait_until_open()
    inventory_page.add_product("Sauce Labs Backpack")
    inventory_page.open_cart()

    cart_page = CartPage(driver)
    cart_page.wait_until_open()
    assert cart_page.item_names() == ["Sauce Labs Backpack"]

    cart_page.remove_product("Sauce Labs Backpack")
    assert cart_page.item_names() == []
