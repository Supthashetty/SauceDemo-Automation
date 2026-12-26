
from selenium.webdriver.common.by import By


class ProductPage:

    def __init__(self, driver):
        self.driver = driver

    def add_backpack(self):
        self.driver.find_element(
            By.XPATH,
            "//div[text()='Sauce Labs Backpack']/ancestor::div[contains(@class,'inventory_item')]//button"
        ).click()

    def cart_count(self):
        return self.driver.find_element(
            By.CLASS_NAME, "shopping_cart_badge"
        ).text
