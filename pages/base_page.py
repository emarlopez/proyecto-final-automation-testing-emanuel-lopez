#Clase base para los Page Objects del framework.

from selenium.common.exceptions import StaleElementReferenceException
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from utils.config import Config


class BasePage:
    """Contiene acciones comunes reutilizables por todas las páginas."""

    def __init__(self, driver):
        """Inicializa el driver y la espera explícita."""

        self.driver = driver

        self.wait = WebDriverWait(
            driver,
            Config.DEFAULT_TIMEOUT
        )

    def open(self, url):
        """Abre una URL en el navegador."""

        self.driver.get(url)

    def find_element(self, locator):
        """Espera hasta que un elemento sea visible."""

        return self.wait.until(
            EC.visibility_of_element_located(
                locator
            )
        )

    def click(self, locator):
        """
        Espera hasta que un elemento sea clickeable
        y realiza clic.

        Si la referencia queda obsoleta por un cambio
        en el DOM, vuelve a localizar el elemento
        y realiza un único segundo intento.
        """

        try:
            element = self.wait.until(
                EC.element_to_be_clickable(
                    locator
                )
            )

            element.click()

        except StaleElementReferenceException:
            element = self.wait.until(
                EC.element_to_be_clickable(
                    locator
                )
            )

            element.click()

    def write(self, locator, text):
        """
        Limpia un campo e ingresa texto.

        Si el DOM cambia durante la interacción,
        vuelve a localizar el elemento.
        """

        try:
            element = self.find_element(
                locator
            )

            element.clear()
            element.send_keys(text)

        except StaleElementReferenceException:
            element = self.find_element(
                locator
            )

            element.clear()
            element.send_keys(text)

    def get_text(self, locator):
        """
        Obtiene el texto visible de un elemento.

        Si la referencia queda obsoleta,
        vuelve a localizar el elemento.
        """

        try:
            element = self.find_element(
                locator
            )

            return element.text

        except StaleElementReferenceException:
            element = self.find_element(
                locator
            )

            return element.text

    def is_visible(self, locator):
        """Verifica si un elemento está visible."""

        try:
            self.find_element(
                locator
            )

            return True

        except Exception:
            return False

    def is_not_visible(self, locator):
        """Verifica que un elemento ya no esté visible."""

        return self.wait.until(
            EC.invisibility_of_element_located(
                locator
            )
        )