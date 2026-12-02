from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class InventoryPage:
    TITLE = (By.CLASS_NAME, "title")
    CART_LINK = (By.CLASS_NAME, "shopping_cart_link")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def wait_until_open(self):
        return self.wait.until(EC.visibility_of_element_located(self.TITLE))

    def add_product(self, product_name):
        product = (
            By.XPATH,
            f"//div[@data-test='inventory-item' and "
            f".//*[@data-test='inventory-item-name' and normalize-space()='{product_name}']]//button",
        )
        self.wait.until(EC.element_to_be_clickable(product)).click()

    def open_cart(self):
        self.wait.until(EC.element_to_be_clickable(self.CART_LINK)).click()
