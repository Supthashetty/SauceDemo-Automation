import pytest
from pages.login_page import LoginPage
from pages.Products_page import ProductPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage


@pytest.mark.regression
def test_checkout_order(driver, open_application):

    driver = open_application

    # Step 1: Login
    login_page = LoginPage(driver)
    login_page.login("standard_user", "secret_sauce")

    # Step 2: Add Backpack to cart
    product_page = ProductPage(driver)
    product_page.add_backpack()

    # Step 3: Create CartPage object
    cart_page = CartPage(driver)

    # Step 4: Open cart
    cart_page.open_cart()

    # Step 5: Click Checkout
    cart_page.click_checkout()

    # Step 6: Enter customer information
    checkout_page = CheckoutPage(driver)
    checkout_page.checkout("Suptha", "Shetty", "575001")

    # Step 7: Click Finish
    checkout_page.click_finish()

    # Step 8: Verify order confirmation
    assert checkout_page.get_success_message() == "Thank you for your order!"
