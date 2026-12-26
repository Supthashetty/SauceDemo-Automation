from selenium.webdriver.common.by import By

from pages.Products_page import ProductPage
from pages.login_page import LoginPage



def test_productspage(driver,open_application):
    driver = open_application

    login_page = LoginPage(driver)
    login_page.login("standard_user", "secret_sauce")

    product_page = ProductPage(driver)
    product_page.add_backpack()

    cart_count = product_page.cart_count()
    assert cart_count == "1"

