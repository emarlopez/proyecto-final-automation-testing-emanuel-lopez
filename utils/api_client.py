"""Cliente reutilizable para realizar peticiones HTTP."""

import requests

from utils.config import Config
from utils.logger import get_logger


logger = get_logger("APIClient")


class APIClient:
    """Centraliza las peticiones HTTP utilizadas por las pruebas API."""

    def __init__(self):
        self.base_url = Config.API_BASE_URL

    def get(self, endpoint):
        """Realiza una petición GET."""

        url = f"{self.base_url}{endpoint}"

        logger.info(
            "Ejecutando GET: %s",
            url
        )

        response = requests.get(
            url,
            timeout=10
        )

        logger.info(
            "GET finalizado con status code: %s",
            response.status_code
        )

        return response

    def post(self, endpoint, payload):
        """Realiza una petición POST."""

        url = f"{self.base_url}{endpoint}"

        logger.info(
            "Ejecutando POST: %s",
            url
        )

        response = requests.post(
            url,
            json=payload,
            timeout=10
        )

        logger.info(
            "POST finalizado con status code: %s",
            response.status_code
        )

        return response

    def delete(self, endpoint):
        """Realiza una petición DELETE."""

        url = f"{self.base_url}{endpoint}"

        logger.info(
            "Ejecutando DELETE: %s",
            url
        )

        response = requests.delete(
            url,
            timeout=10
        )

        logger.info(
            "DELETE finalizado con status code: %s",
            response.status_code
        )

        return response

    