
import logging
from pathlib import Path


# Obtener la carpeta raíz del proyecto
CARPETA_PROYECTO = Path(__file__).resolve().parents[1]

# Crear la carpeta logs dentro del proyecto
CARPETA_LOGS = CARPETA_PROYECTO / "logs"
CARPETA_LOGS.mkdir(parents=True, exist_ok=True)

# Ruta del archivo de registro
RUTA_LOG = CARPETA_LOGS / "automation.log"


def obtener_logger(nombre):

    logger = logging.getLogger(nombre)

    if not logger.handlers:

        logger.setLevel(logging.INFO)

        archivo = logging.FileHandler(
            RUTA_LOG,
            encoding="utf-8"
        )

        formato = logging.Formatter(
            "%(asctime)s - %(levelname)s - %(name)s - %(message)s"
        )

        archivo.setFormatter(formato)

        logger.addHandler(archivo)
        logger.propagate = False

    return logger
