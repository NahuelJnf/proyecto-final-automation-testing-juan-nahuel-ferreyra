
import requests

from utils.logger import obtener_logger


logger = obtener_logger(__name__)


def test_obtener_usuario():

    logger.info("Iniciando prueba GET: obtener usuario")

    url = "https://jsonplaceholder.typicode.com/users/1"

    respuesta = requests.get(url)

    assert respuesta.status_code == 200

    datos = respuesta.json()

    assert datos["id"] == 1
    assert datos["name"] != ""
    assert datos["email"] != ""

    logger.info("Usuario obtenido y datos verificados correctamente")


def test_crear_usuario():

    logger.info("Iniciando prueba POST: crear usuario")

    url = "https://jsonplaceholder.typicode.com/users"

    usuario = {
        "name": "Juan",
        "username": "juan123",
        "email": "juan@test.com"
    }

    respuesta = requests.post(url, json=usuario)

    assert respuesta.status_code == 201

    datos = respuesta.json()

    assert datos["name"] == "Juan"
    assert datos["username"] == "juan123"
    assert datos["email"] == "juan@test.com"
    assert "id" in datos

    logger.info("Usuario creado y respuesta verificada correctamente")


def test_eliminar_usuario():

    logger.info("Iniciando prueba DELETE: eliminar usuario")

    url = "https://jsonplaceholder.typicode.com/users/1"

    respuesta = requests.delete(url)

    assert respuesta.status_code == 200

    logger.info("Solicitud DELETE completada correctamente")


def test_usuario_inexistente():

    logger.info("Iniciando prueba negativa GET: usuario inexistente")

    url = "https://jsonplaceholder.typicode.com/users/999"

    respuesta = requests.get(url)

    assert respuesta.status_code == 404
    assert respuesta.json() == {}

    logger.info("Se verificó correctamente la respuesta 404")
