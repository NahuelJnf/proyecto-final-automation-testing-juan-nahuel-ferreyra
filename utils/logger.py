
import logging
from pathlib import Path


CARPETA_PROYECTO = Path(__file__).resolve().parents[1]

CARPETA_LOGS = CARPETA_PROYECTO / "logs"
CARPETA_LOGS.mkdir(parents=True, exist_ok=True)

RUTA_LOG = CARPETA_LOGS / "automation.log"


def obtener_logger(nombre):

    logger = logging.getLogger(nombre)

    if not logger.handlers:

        logger.setLevel(logging.INFO)

        formato = logging.Formatter(
            "%(asctime)s - %(levelname)s - %(name)s - %(message)s"
        )

        archivo = logging.FileHandler(
            RUTA_LOG,
            encoding="utf-8"
        )

        archivo.setFormatter(formato)

        consola = logging.StreamHandler()
        consola.setFormatter(formato)

        logger.addHandler(archivo)
        logger.addHandler(consola)

        logger.propagate = False

    return logger
