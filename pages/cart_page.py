from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from pages.base_page import BasePage

class CartPage(BasePage):
    """Representa el carrito de compras de SauceDemo."""

    PAGE_TITLE = (
        By.CSS_SELECTOR,
        ".title"
    )

    PRODUCT_NAME = (
        By.CLASS_NAME,
        "inventory_item_name"
    )

    REMOVE_BUTTON = (
        By.ID,
        "remove-sauce-labs-backpack"
    )

    CHECKOUT_BUTTON = (
        By.ID,
        "checkout"
    )

    def get_page_title(self):
        """Obtiene el título del carrito."""
        return self.get_text(self.PAGE_TITLE)

    def get_product_name(self):
        """Obtiene el nombre del producto agregado."""
        return self.get_text(self.PRODUCT_NAME)

    def remove_backpack(self):
        """Elimina Sauce Labs Backpack del carrito."""
        self.click(self.REMOVE_BUTTON)

    def start_checkout(self):
        """Inicia el proceso de checkout."""
        self.click(self.CHECKOUT_BUTTON)

    def is_product_removed(self):
        """Verifica que el producto ya no esté visible en el carrito."""
        return self.is_not_visible(self.PRODUCT_NAME)