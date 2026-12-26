
from selenium.webdriver.common.by import By


class CheckoutPage:

    FIRST_NAME = (By.ID, "first-name")
    LAST_NAME = (By.ID, "last-name")
    POSTAL_CODE = (By.ID, "postal-code")
    CONTINUE = (By.ID, "continue")
    FINISH = (By.ID, "finish")
    SUCCESS_MESSAGE = (By.CLASS_NAME, "complete-header")

    def __init__(self, driver):
        self.driver = driver

    def enter_firstname(self, firstname):
        self.driver.find_element(*self.FIRST_NAME).send_keys(firstname)

    def enter_lastname(self, lastname):
        self.driver.find_element(*self.LAST_NAME).send_keys(lastname)

    def enter_postalcode(self, postalcode):
        self.driver.find_element(*self.POSTAL_CODE).send_keys(postalcode)

    def click_continue(self):
        self.driver.find_element(*self.CONTINUE).click()

    def click_finish(self):
        self.driver.find_element(*self.FINISH).click()

    def get_success_message(self):
        return self.driver.find_element(*self.SUCCESS_MESSAGE).text

    def checkout(self, firstname, lastname, postalcode):
        self.enter_firstname(firstname)
        self.enter_lastname(lastname)
        self.enter_postalcode(postalcode)
        self.click_continue()
