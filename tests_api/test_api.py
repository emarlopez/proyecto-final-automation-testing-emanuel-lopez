import pytest
import requests
from utils.logger import logger

from utils.api_client import APIClient
api_client = APIClient()


def test_get_usuario():
    """Verifica la consulta exitosa de un usuario."""

    response = api_client.get("/users/1")

    # Validar código HTTP
    assert response.status_code == 200

    # Convertir respuesta JSON
    body = response.json()

    # Validar estructura
    assert "id" in body
    assert "name" in body
    assert "email" in body

    # Validar contenido
    assert body["id"] == 1
    assert body["email"]


def test_crear_recurso():
    """Verifica la creación de un recurso mediante POST."""

    payload = {
        "title": "Framework Automation Testing",
        "body": "Trabajo Final Integrador",
        "userId": 1
    }

    response = api_client.post(
        "/posts",
        payload
    )

    # JSONPlaceholder responde 201 en una creación simulada.
    assert response.status_code == 201

    body = response.json()

    assert body["title"] == payload["title"]
    assert body["body"] == payload["body"]
    assert body["userId"] == payload["userId"]

    # Validar que la API devuelve un ID.
    assert "id" in body


def test_eliminar_recurso():
    """Verifica la eliminación de un recurso mediante DELETE."""

    response = api_client.delete(
        "/posts/1"
    )

    # JSONPlaceholder simula correctamente la eliminación.
    assert response.status_code == 200


def test_get_usuario_inexistente():
    """Verifica la respuesta al consultar un usuario inexistente."""

    response = api_client.get(
        "/users/999"
    )

    # Validar código HTTP esperado.
    assert response.status_code == 404

    # Validar que la respuesta no contenga datos.
    body = response.json()

    assert body == {}