
from selenium.webdriver.common.by import By


class CartPage:

    CART_ICON = (By.CLASS_NAME, "shopping_cart_link")
    PRODUCT_NAME = (By.CLASS_NAME, "inventory_item_name")
    PRODUCT_QUANTITY = (By.CLASS_NAME, "cart_quantity")
    CHECKOUT = (By.ID, "checkout")

    def __init__(self, driver):
        self.driver = driver

    def open_cart(self):
        self.driver.find_element(*self.CART_ICON).click()

    def get_product_name(self):
        return self.driver.find_element(*self.PRODUCT_NAME).text

    def get_product_quantity(self):
        return self.driver.find_element(*self.PRODUCT_QUANTITY).text

    def click_checkout(self):
        self.driver.find_element(*self.CHECKOUT).click()
