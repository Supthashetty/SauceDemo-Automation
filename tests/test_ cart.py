from conftest import open_application
from pages.login_page import LoginPage
from pages.Products_page import ProductPage
from pages.cart_page import CartPage
import pytest

@pytest.mark.skip(reason="Feature not implemented")
def test_cart_product_details(open_application, driver):

    # Step 1: Open SauceDemo
    driver = open_application

    # Step 2: Login
    login_page = LoginPage(driver)
    login_page.login("standard_user", "secret_sauce")

    # Step 3: Add Backpack to cart
    product_page = ProductPage(driver)
    product_page.add_backpack()

    # Step 4: Verify cart badge count
    assert product_page.cart_count() == "1"

    # Step 5: Open cart
    cart_page = CartPage(driver)
    cart_page.open_cart()

    # Step 6: Verify product name
    product_name = cart_page.get_product_name()
    assert product_name == "Sauce Labs Backpack"

    # Step 7: Verify product quantity
    quantity = cart_page.get_product_quantity()
    assert quantity == "1"
