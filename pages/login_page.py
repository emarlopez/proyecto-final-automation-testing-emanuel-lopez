from selenium import webdriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from utils.logger import get_logger
from pages.base_page import BasePage



logger = get_logger("LoginPage")


class LoginPage(BasePage):
    """Representa la página de inicio de sesión de SauceDemo."""

    USERNAME_INPUT = (
        By.ID,
        "user-name"
    )

    PASSWORD_INPUT = (
        By.ID,
        "password"
    )

    LOGIN_BUTTON = (
        By.ID,
        "login-button"
    )

    ERROR_MESSAGE = (
        By.CSS_SELECTOR,
        "[data-test='error']"
    )

    def open_login_page(self):
        """Abre la página de inicio de sesión."""

        logger.info("Abriendo página de login")

        self.open(
            Config.UI_BASE_URL
        )

    def login(self, username, password):
        """Completa las credenciales y realiza el login."""

        logger.info(
            "Ingresando credenciales para el usuario: %s",
            username
        )

        self.write(
            self.USERNAME_INPUT,
            username
        )

        self.write(
            self.PASSWORD_INPUT,
            password
        )

        self.click(
            self.LOGIN_BUTTON
        )

        logger.info(
            "Solicitud de login enviada"
        )

    def get_error_message(self):
        """Devuelve el mensaje de error mostrado."""

        logger.info(
            "Obteniendo mensaje de error de login"
        )

        return self.get_text(
            self.ERROR_MESSAGE
        )