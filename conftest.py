
import pytest
import pytest_html
import base64

from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.common.exceptions import WebDriverException
from pathlib import Path
from datetime import datetime


# Crear carpetas necesarias
Path("reports").mkdir(parents=True, exist_ok=True)
Path("screenshots").mkdir(parents=True, exist_ok=True)


@pytest.fixture
def driver():

    options = Options()
    options.add_argument("--start-maximized")
    options.add_argument("--incognito")
    options.add_argument("--disable-notifications")

    navegador = webdriver.Chrome(options=options)

    yield navegador

    try:
        navegador.quit()
    except WebDriverException:
        pass


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):

    resultado = yield
    reporte = resultado.get_result()

    if reporte.when == "call" and reporte.failed:

        navegador = item.funcargs.get("driver")

        if navegador:

            try:
                carpeta = Path("screenshots")
                carpeta.mkdir(parents=True, exist_ok=True)

                fecha = datetime.now().strftime("%Y%m%d_%H%M%S")
                nombre_prueba = item.name.replace("[", "_").replace("]", "")

                ruta = carpeta / f"{nombre_prueba}_{fecha}.png"

                captura_guardada = navegador.save_screenshot(str(ruta))

                if captura_guardada:

                    print(f"\nCaptura guardada: {ruta}")

                    imagen_base64 = base64.b64encode(
                        ruta.read_bytes()
                    ).decode("utf-8")

                    html_imagen = (
                        f'<div>'
                        f'<img src="data:image/png;base64,{imagen_base64}" '
                        f'alt="Captura de pantalla del error" '
                        f'style="max-width: 100%; height: auto;" '
                        f'onclick="window.open(this.src)" />'
                        f'</div>'
                    )

                    extras = getattr(reporte, "extras", [])

                    extras.append(
                        pytest_html.extras.html(html_imagen)
                    )

                    reporte.extras = extras

            except WebDriverException:
                print(
                    "\nNo se pudo obtener la captura: "
                    "el navegador ya no está disponible."
                )
