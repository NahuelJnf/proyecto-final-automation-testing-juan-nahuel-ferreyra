
import csv
import pytest

from pathlib import Path
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from utils.logger import obtener_logger


logger = obtener_logger(__name__)


def leer_datos_login():

    ruta = Path(__file__).resolve().parents[2] / "test_data" / "login_data.csv"

    with open(ruta, newline="", encoding="utf-8") as archivo:
        lector = csv.DictReader(archivo)

        return [
            (fila["username"], fila["password"], fila["expected"])
            for fila in lector
        ]


@pytest.mark.parametrize(
    "username, password, expected",
    leer_datos_login()
)
def test_login_parametrizado(driver, username, password, expected):

    login_page = LoginPage(driver)

    login_page.open()
    login_page.login(username, password)

    if expected == "success":
        assert "inventory" in driver.current_url

    else:
        mensaje = login_page.get_error_message()
        assert expected in mensaje


def test_visualizar_inventario(driver):

    logger.info("Iniciando prueba de visualización del inventario")

    login_page = LoginPage(driver)
    login_page.open()
    login_page.login("standard_user", "secret_sauce")

    inventory_page = InventoryPage(driver)

    assert inventory_page.get_title() == "Products"
    logger.info("Título del inventario verificado correctamente")

    assert inventory_page.get_products_count() == 6
    logger.info("Se verificaron los 6 productos del inventario")


def test_agregar_producto_al_carrito(driver):

    login_page = LoginPage(driver)
    login_page.open()
    login_page.login("standard_user", "secret_sauce")

    inventory_page = InventoryPage(driver)
    inventory_page.add_first_product_to_cart()

    assert inventory_page.get_cart_count() == 1


def test_quitar_producto_del_carrito(driver):

    login_page = LoginPage(driver)
    login_page.open()
    login_page.login("standard_user", "secret_sauce")

    inventory_page = InventoryPage(driver)
    inventory_page.add_first_product_to_cart()
    inventory_page.open_cart()

    cart_page = CartPage(driver)

    assert cart_page.get_products_count() == 1

    cart_page.remove_first_product()

    assert len(driver.find_elements(*CartPage.CART_ITEMS)) == 0


def test_completar_compra(driver):

    login_page = LoginPage(driver)
    login_page.open()
    login_page.login("standard_user", "secret_sauce")

    inventory_page = InventoryPage(driver)
    inventory_page.add_first_product_to_cart()
    inventory_page.open_cart()

    cart_page = CartPage(driver)

    assert cart_page.get_products_count() == 1

    cart_page.proceed_to_checkout()

    checkout_page = CheckoutPage(driver)

    checkout_page.fill_information(
        "Juan",
        "Ferreyra",
        "1824"
    )

    checkout_page.continue_checkout()
    checkout_page.finish_checkout()

    mensaje = checkout_page.get_confirmation_message()

    assert mensaje == "Thank you for your order!"
