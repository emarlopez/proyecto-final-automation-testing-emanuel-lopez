from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from pages.base_page import BasePage

class CheckoutPage(BasePage):
    """Representa las pantallas del checkout de SauceDemo."""

    # Localizadores

    FIRST_NAME_INPUT = (
        By.ID,
        "first-name"
    )

    LAST_NAME_INPUT = (
        By.ID,
        "last-name"
    )

    POSTAL_CODE_INPUT = (
        By.ID,
        "postal-code"
    )

    CONTINUE_BUTTON = (
        By.ID,
        "continue"
    )

    FINISH_BUTTON = (
        By.ID,
        "finish"
    )

    COMPLETE_MESSAGE = (
        By.CLASS_NAME,
        "complete-header"
    )

    ERROR_MESSAGE = (
        By.CSS_SELECTOR,
        "[data-test='error']"
    )

    # Métodos

    def complete_customer_information(
        self,
        first_name,
        last_name,
        postal_code
    ):
        """Completa los datos requeridos para realizar la compra."""

        self.write(
            self.FIRST_NAME_INPUT,
            first_name
        )

        self.write(
            self.LAST_NAME_INPUT,
            last_name
        )

        self.write(
            self.POSTAL_CODE_INPUT,
            postal_code
        )

    def _checkout_responded(self, driver):
        """
        Verifica si el checkout avanzó o mostró
        un mensaje de validación.
        """

        advanced_to_overview = (
            driver.current_url.endswith(
                "checkout-step-two.html"
            )
        )

        error_elements = driver.find_elements(
            *self.ERROR_MESSAGE
        )

        error_is_visible = any(
            element.is_displayed()
            for element in error_elements
        )

        return advanced_to_overview or error_is_visible

    def continue_checkout(self):
        """
        Presiona Continue y espera la respuesta del checkout.

        Si el primer clic no produce ningún cambio,
        realiza un único segundo intento mediante JavaScript.
        """

        self.click(
            self.CONTINUE_BUTTON
        )

        try:
            short_wait = WebDriverWait(
                self.driver,
                3
            )

            short_wait.until(
                self._checkout_responded
            )

        except TimeoutException:
            continue_button = self.wait.until(
                EC.presence_of_element_located(
                    self.CONTINUE_BUTTON
                )
            )

            self.driver.execute_script(
                "arguments[0].click();",
                continue_button
            )

            self.wait.until(
                self._checkout_responded
            )

    def finish_checkout(self):
        """Finaliza la compra."""

        self.click(
            self.FINISH_BUTTON
        )

    def get_complete_message(self):
        """Obtiene el mensaje de confirmación de la compra."""

        return self.get_text(
            self.COMPLETE_MESSAGE
        )

    def get_error_message(self):
        """Obtiene el mensaje de validación del checkout."""

        return self.get_text(
            self.ERROR_MESSAGE
        )