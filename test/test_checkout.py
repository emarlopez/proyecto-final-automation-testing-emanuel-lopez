from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage
from utils.data_reader import read_json


# Datos externos utilizados por las pruebas.
login_data = read_json("login_data.json")
checkout_data = read_json("checkout_data.json")


def test_checkout_exitoso(driver):
    """Verifica el flujo completo de una compra exitosa."""

    login_page = LoginPage(driver)
    inventory_page = InventoryPage(driver)
    cart_page = CartPage(driver)
    checkout_page = CheckoutPage(driver)

    user = login_data["valid_user"]
    customer = checkout_data["valid_customer"]

    # Login
    login_page.open_login_page()

    login_page.login(
        user["username"],
        user["password"]
    )

    assert inventory_page.get_page_title() == "Products"

    # Agregar producto al carrito
    inventory_page.add_backpack_to_cart()

    assert inventory_page.get_cart_quantity() == "1"

    # Abrir carrito
    inventory_page.open_cart()

    assert (
        cart_page.get_product_name()
        == "Sauce Labs Backpack"
    )

    # Iniciar Checkout
    cart_page.start_checkout()

    # Completar datos personales
    checkout_page.complete_customer_information(
        customer["first_name"],
        customer["last_name"],
        customer["postal_code"]
    )

    # Continuar al resumen
    checkout_page.continue_checkout()

    # Finalizar compra
    checkout_page.finish_checkout()

    # Validar compra exitosa
    assert (
        checkout_page.get_complete_message()
        == "Thank you for your order!"
    )


def test_checkout_sin_codigo_postal(driver):
    """Verifica que no sea posible continuar sin código postal."""

    login_page = LoginPage(driver)
    inventory_page = InventoryPage(driver)
    cart_page = CartPage(driver)
    checkout_page = CheckoutPage(driver)

    user = login_data["valid_user"]
    customer = checkout_data["invalid_customer"]

    # Login
    login_page.open_login_page()

    login_page.login(
        user["username"],
        user["password"]
    )

    assert inventory_page.get_page_title() == "Products"

    # Agregar producto al carrito
    inventory_page.add_backpack_to_cart()

    assert inventory_page.get_cart_quantity() == "1"

    # Abrir carrito
    inventory_page.open_cart()

    assert (
        cart_page.get_product_name()
        == "Sauce Labs Backpack"
    )

    # Iniciar Checkout
    cart_page.start_checkout()

    # Completar datos sin código postal
    checkout_page.complete_customer_information(
        customer["first_name"],
        customer["last_name"],
        customer["postal_code"]
    )

    # Intentar continuar
    checkout_page.continue_checkout()

    # Validar mensaje de error
    assert (
        checkout_page.get_error_message()
        == "Error: Postal Code is required"
    )