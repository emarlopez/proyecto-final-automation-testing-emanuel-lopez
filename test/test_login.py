from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
import pytest
from utils.data import leer_csv_login
from utils.logger import logger
from pages.login_page import LoginPage
from utils.data_reader import read_json


login_data = read_json("login_data.json")


def test_login_exitoso(driver):
    """Verifica el acceso utilizando credenciales válidas."""

    login_page = LoginPage(driver)
    inventory_page = InventoryPage(driver)

    valid_user = login_data["valid_user"]

    login_page.open_login_page()

    login_page.login(
        valid_user["username"],
        valid_user["password"]
    )

    assert inventory_page.get_page_title() == "Products"


   
@pytest.mark.parametrize(
    "user_data",
    login_data["invalid_users"]
)
def test_login_invalido(driver, user_data):
    """Verifica que no sea posible acceder con credenciales inválidas."""

    login_page = LoginPage(driver)

    login_page.open_login_page()

    login_page.login(
        user_data["username"],
        user_data["password"]
    )

    assert login_page.is_visible(
        login_page.ERROR_MESSAGE
    )