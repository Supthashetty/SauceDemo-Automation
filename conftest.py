import os
import logging
import pytest
from selenium import webdriver
from logger import get_logger

logger = get_logger()

    # os.makedirs("logs", exist_ok=True)
    #
    # logging.basicConfig(
    #     filename="logs/automation.log",
    #     level=logging.INFO,
    #     format="%(asctime)s - %(levelname)s - %(message)s",
    #     force=True
    # )


@pytest.fixture
def driver():
    options = webdriver.FirefoxOptions()

    if os.getenv("CI") == "true":
        options.add_argument("--headless")

    browser = webdriver.Firefox(options=options)
    yield browser
    logger.info("Browser launched successfully")
    browser.quit()

@pytest.fixture
def open_application(driver):
        driver.get("https://www.saucedemo.com")
        logger.info("SauceDemo application opened")
        return driver

@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    if report.when == "call":
        if report.passed:
            print(f"{item.name} - Passed")

        elif report.failed:
            print(f"{item.name} - Failed")

            driver = item.funcargs.get("open_application")

            os.makedirs("screenshots", exist_ok=True)

            screenshot_path = os.path.join("screenshots", f"{item.name}.png")

            driver.save_screenshot(screenshot_path)
            logger.info("Screenshot saved: %s", screenshot_path)

