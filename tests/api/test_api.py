
import requests

from utils.logger import obtener_logger


logger = obtener_logger(__name__)

BASE_URL = "https://jsonplaceholder.typicode.com"


def test_obtener_usuario():

    logger.info("Iniciando prueba GET: obtener usuario")

    respuesta = requests.get(
        f"{BASE_URL}/users/1",
        timeout=10
    )

    assert respuesta.status_code == 200

    datos = respuesta.json()

    assert datos["id"] == 1
    assert datos["name"] != ""
    assert datos["email"] != ""

    logger.info("Usuario obtenido y datos verificados correctamente")


def test_crear_usuario():

    logger.info("Iniciando prueba POST: crear usuario")

    usuario = {
        "name": "Juan",
        "username": "juan123",
        "email": "juan@test.com"
    }

    respuesta = requests.post(
        f"{BASE_URL}/users",
        json=usuario,
        timeout=10
    )

    assert respuesta.status_code == 201

    datos = respuesta.json()

    assert datos["name"] == usuario["name"]
    assert datos["username"] == usuario["username"]
    assert datos["email"] == usuario["email"]
    assert "id" in datos

    logger.info("Usuario creado y respuesta verificada correctamente")


def test_eliminar_usuario():

    logger.info("Iniciando prueba DELETE: eliminar usuario")

    respuesta = requests.delete(
        f"{BASE_URL}/users/1",
        timeout=10
    )

    assert respuesta.status_code == 200

    logger.info("Solicitud DELETE completada correctamente")


def test_usuario_inexistente():

    logger.info("Iniciando prueba negativa GET: usuario inexistente")

    respuesta = requests.get(
        f"{BASE_URL}/users/999",
        timeout=10
    )

    assert respuesta.status_code == 404
    assert respuesta.json() == {}

    logger.info("Se verificó correctamente la respuesta 404")
