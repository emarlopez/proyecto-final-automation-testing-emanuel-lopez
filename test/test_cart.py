"""Pruebas automatizadas correspondientes al carrito."""

from pages.cart_page import CartPage
from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage
from utils.data_reader import read_json


login_data = read_json("login_data.json")


def test_agregar_producto_al_carrito(driver):
    """Verifica que un producto pueda agregarse correctamente al carrito."""

    login_page = LoginPage(driver)
    inventory_page = InventoryPage(driver)
    cart_page = CartPage(driver)

    user = login_data["valid_user"]

    # Login
    login_page.open_login_page()

    login_page.login(
        user["username"],
        user["password"]
    )

    # Agregar producto
    inventory_page.add_backpack_to_cart()

    assert inventory_page.get_cart_quantity() == "1"

    # Abrir carrito
    inventory_page.open_cart()

    assert cart_page.get_page_title() == "Your Cart"

    assert (
        cart_page.get_product_name()
        == "Sauce Labs Backpack"
    )

def test_eliminar_producto_del_carrito(driver):
    """Verifica que un producto pueda eliminarse del carrito."""

    login_page = LoginPage(driver)
    inventory_page = InventoryPage(driver)
    cart_page = CartPage(driver)

    user = login_data["valid_user"]

    # Login
    login_page.open_login_page()

    login_page.login(
        user["username"],
        user["password"]
    )

    # Agregar producto
    inventory_page.add_backpack_to_cart()

    assert inventory_page.get_cart_quantity() == "1"

    # Abrir carrito
    inventory_page.open_cart()

    assert (
        cart_page.get_product_name()
        == "Sauce Labs Backpack"
    )

    # Eliminar producto
    cart_page.remove_backpack()

    # Validar que desapareció
    assert cart_page.is_product_removed()