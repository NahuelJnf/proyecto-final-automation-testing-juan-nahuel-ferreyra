
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class CartPage:

    CART_ITEMS = (By.CLASS_NAME, "cart_item")
    CART_LIST = (By.CLASS_NAME, "cart_list")
    REMOVE_BUTTON = (By.CSS_SELECTOR, ".cart_item button")
    CHECKOUT_BUTTON = (By.ID, "checkout")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def get_products_count(self):

        self.wait.until(
            EC.presence_of_element_located(self.CART_LIST)
        )

        return len(
            self.driver.find_elements(*self.CART_ITEMS)
        )

    def remove_first_product(self):

        boton = self.wait.until(
            EC.element_to_be_clickable(self.REMOVE_BUTTON)
        )

        boton.click()

        self.wait.until(
            EC.invisibility_of_element_located(self.CART_ITEMS)
        )

    def proceed_to_checkout(self):

        self.wait.until(
            EC.element_to_be_clickable(self.CHECKOUT_BUTTON)
        ).click()
