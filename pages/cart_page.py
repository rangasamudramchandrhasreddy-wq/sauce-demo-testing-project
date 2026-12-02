from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class CartPage:
    TITLE = (By.CLASS_NAME, "title")
    CART_ITEMS = (By.CLASS_NAME, "cart_item")
    CHECKOUT_BUTTON = (By.ID, "checkout")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def wait_until_open(self):
        return self.wait.until(EC.visibility_of_element_located(self.TITLE))

    def item_names(self):
        return [
            item.find_element(By.CLASS_NAME, "inventory_item_name").text
            for item in self.driver.find_elements(*self.CART_ITEMS)
        ]

    def remove_product(self, product_name):
        item = (
            By.XPATH,
            f"//div[contains(concat(' ', normalize-space(@class), ' '), ' cart_item ') and "
            f".//*[@data-test='inventory-item-name' and normalize-space()='{product_name}']]//button",
        )
        self.wait.until(EC.element_to_be_clickable(item)).click()

    def start_checkout(self):
        self.wait.until(EC.element_to_be_clickable(self.CHECKOUT_BUTTON)).click()
