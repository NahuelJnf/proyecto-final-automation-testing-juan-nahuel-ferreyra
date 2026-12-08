
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class InventoryPage:

    TITLE = (By.CLASS_NAME, "title")
    PRODUCTS = (By.CLASS_NAME, "inventory_item")
    CART_BADGE = (By.CLASS_NAME, "shopping_cart_badge")
    CART_BUTTON = (By.CLASS_NAME, "shopping_cart_link")
    ADD_BUTTONS = (By.CSS_SELECTOR, ".inventory_item button")
    CART_LIST = (By.CLASS_NAME, "cart_list")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def get_title(self):
        elemento = self.wait.until(
            EC.visibility_of_element_located(self.TITLE)
        )
        return elemento.text

    def get_products_count(self):
        self.wait.until(
            EC.presence_of_all_elements_located(self.PRODUCTS)
        )
        return len(self.driver.find_elements(*self.PRODUCTS))

    def add_first_product_to_cart(self):
        boton = self.wait.until(
            EC.element_to_be_clickable(self.ADD_BUTTONS)
        )
        boton.click()

        self.wait.until(
            EC.visibility_of_element_located(self.CART_BADGE)
        )

    def get_cart_count(self):
        badges = self.driver.find_elements(*self.CART_BADGE)

        if badges:
            return int(badges[0].text)

        return 0

    def open_cart(self):
        self.wait.until(
            EC.element_to_be_clickable(self.CART_BUTTON)
        ).click()

        self.wait.until(
            EC.presence_of_element_located(self.CART_LIST)
        )
