"""Configuración general del framework de automatización."""


class Config:
    """Contiene la configuración utilizada por las pruebas."""

    UI_BASE_URL = "https://www.saucedemo.com/"
    API_BASE_URL = "https://jsonplaceholder.typicode.com"

    BROWSER = "chrome"
    DEFAULT_TIMEOUT = 10
    