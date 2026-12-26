from selenium.webdriver.common.by import By
import pytest
from pages import login_page
from pages.login_page import LoginPage
import logging
from logger import get_logger
from selenium.common.exceptions import NoSuchElementException
import os
logger = get_logger()





# @pytest.mark.parametrize ("username, password, expected_result",
#     [("standard_user", "secret_sauce", "success"),
#     ("standard_user", "wrongPassword", "error"),
#     ("  ", " ", "error")])

@pytest.mark.smoke
def test_validlogin(driver, open_application, caplog):
    username = os.getenv("SAUCE_USERNAME")
    password = os.getenv("SAUCE_PASSWORD")

    assert username, "SAUCE_USERNAME is not configured"
    assert password, "SAUCE_PASSWORD is not configured"

    with caplog.at_level(logging.INFO):
        logger.info("started login test")
        driver = open_application

        login_page = LoginPage(driver)
        login_page.login(username, password)
        assert "started login test" in caplog.text
        # if expected_result == "success":

        title = driver.find_element(By.CLASS_NAME, "title").text
        assert title == "Products"
        logger.info("login pass")
        assert "login pass" in caplog.text
#         else:
#
#             error = driver.find_element(By.CLASS_NAME, "error-message-container")
#             assert error.is_displayed()
#             assert error.text != ""
#             logger.info("login fail")
#             assert "login fail" in caplog.text
#
#
#
# def test_logger_exception(open_application):
#     driver = open_application
#
#     with pytest.raises(NoSuchElementException):
#         driver.find_element(By.ID, "wrong-id")
