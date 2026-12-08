
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class CartPage:

    CART_ITEMS = (By.CLASS_NAME, "cart_item")
    REMOVE_BUTTON = (By.CSS_SELECTOR, ".cart_item button")
    CHECKOUT_BUTTON = (By.ID, "checkout")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def get_products_count(self):
        elementos = self.wait.until(
            EC.presence_of_all_elements_located(self.CART_ITEMS)
        )
        return len(elementos)

    def remove_first_product(self):
        boton = self.wait.until(
            EC.element_to_be_clickable(self.REMOVE_BUTTON)
        )
        boton.click()

    def proceed_to_checkout(self):
        boton = self.wait.until(
            EC.element_to_be_clickable(self.CHECKOUT_BUTTON)
        )
        boton.click()
