from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from pages.base_page import BasePage


class InventoryPage(BasePage):
    """Representa la página de productos de SauceDemo."""

    PAGE_TITLE = (By.CSS_SELECTOR, ".title")

    BACKPACK_ADD_BUTTON = (
        By.ID,
        "add-to-cart-sauce-labs-backpack"
    )

    CART_LINK = (
        By.CLASS_NAME,
        "shopping_cart_link"
    )

    CART_BADGE = (
        By.CLASS_NAME,
        "shopping_cart_badge"
    )

    def get_page_title(self):
        """Devuelve el título mostrado en la página."""
        return self.get_text(self.PAGE_TITLE)

    def add_backpack_to_cart(self):
        """Agrega Sauce Labs Backpack al carrito."""
        self.click(self.BACKPACK_ADD_BUTTON)

    def open_cart(self):
        """Abre el carrito de compras."""
        self.click(self.CART_LINK)

    def get_cart_quantity(self):
        """Devuelve la cantidad de productos en el carrito."""
        return self.get_text(self.CART_BADGE)