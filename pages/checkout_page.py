
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class CheckoutPage:

    FIRST_NAME = (By.ID, "first-name")
    LAST_NAME = (By.ID, "last-name")
    POSTAL_CODE = (By.ID, "postal-code")
    CONTINUE_BUTTON = (By.ID, "continue")
    FINISH_BUTTON = (By.ID, "finish")
    COMPLETE_MESSAGE = (By.CLASS_NAME, "complete-header")
    OVERVIEW_TITLE = (By.CLASS_NAME, "title")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def fill_information(self, first_name, last_name, postal_code):
        self.wait.until(
            EC.visibility_of_element_located(self.FIRST_NAME)
        ).send_keys(first_name)

        self.wait.until(
            EC.visibility_of_element_located(self.LAST_NAME)
        ).send_keys(last_name)

        self.wait.until(
            EC.visibility_of_element_located(self.POSTAL_CODE)
        ).send_keys(postal_code)

    def continue_checkout(self):
        self.wait.until(
            EC.element_to_be_clickable(self.CONTINUE_BUTTON)
        ).click()

    def get_overview_title(self):
        elemento = self.wait.until(
            EC.visibility_of_element_located(self.OVERVIEW_TITLE)
        )
        return elemento.text

    def finish_checkout(self):
        self.wait.until(
            EC.element_to_be_clickable(self.FINISH_BUTTON)
        ).click()

    def get_confirmation_message(self):
        elemento = self.wait.until(
            EC.visibility_of_element_located(self.COMPLETE_MESSAGE)
        )
        return elemento.text
