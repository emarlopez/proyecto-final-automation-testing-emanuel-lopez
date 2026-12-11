"""Configuración centralizada de logs del framework."""

import logging
from pathlib import Path


def get_logger(name):
    """Crea y devuelve un logger reutilizable."""

    log_directory = Path("logs")
    log_directory.mkdir(
        parents=True,
        exist_ok=True
    )

    log_file = log_directory / "automation.log"

    logger = logging.getLogger(name)
    logger.setLevel(logging.INFO)

    # Evita duplicar mensajes si el logger ya fue configurado.
    if not logger.handlers:

        file_handler = logging.FileHandler(
            log_file,
            encoding="utf-8"
        )

        formatter = logging.Formatter(
            "%(asctime)s | %(levelname)s | "
            "%(name)s | %(message)s"
        )

        file_handler.setFormatter(formatter)

        logger.addHandler(file_handler)

    return logger