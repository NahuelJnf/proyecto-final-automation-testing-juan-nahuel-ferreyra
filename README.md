
# Proyecto Final - Automation Testing

## Descripción

Proyecto de automatización de pruebas QA desarrollado con Python, Selenium WebDriver, Pytest y Requests.

El objetivo fue validar funcionalidades de una aplicación web mediante pruebas automatizadas de interfaz (UI) y pruebas de API REST.

## Tecnologías utilizadas

- Python
- Selenium WebDriver
- Pytest
- Requests
- Pytest HTML
- Google Chrome
- Git y GitHub

## Estructura del proyecto

```text
Proyecto-Final-Automation-Testing/
│
├── pages/
│   ├── login_page.py
│   ├── inventory_page.py
│   ├── cart_page.py
│   └── checkout_page.py
│
├── tests/
│   ├── ui/
│   │   └── test_browser.py
│   └── api/
│       └── test_api.py
│
├── test_data/
│   └── login_data.csv
│
├── utils/
│   └── logger.py
│
├── screenshots/
├── reports/
├── logs/
│
├── conftest.py
├── pytest.ini
├── requirements.txt
└── README.md
```

## Pruebas UI

Se automatizaron los siguientes escenarios utilizando Selenium WebDriver y Page Object Model (POM):

- Login parametrizado mediante archivo CSV.
- Visualización del inventario.
- Agregar productos al carrito.
- Quitar productos del carrito.
- Completar el proceso de compra.
- Validación de escenarios positivos y negativos de inicio de sesión.

## Pruebas API

Se utilizaron Requests y JSONPlaceholder para validar:

- GET: obtener usuario.
- POST: crear usuario.
- DELETE: eliminar usuario.
- GET negativo: consultar usuario inexistente.

Se verifican códigos HTTP, contenido JSON y resultados esperados.

## Funcionalidades del framework

- Page Object Model (POM).
- Datos de prueba parametrizados desde CSV.
- Capturas automáticas ante fallos.
- Reportes HTML.
- Logging de ejecución.
- Organización modular de pruebas.
- Configuración centralizada mediante Pytest.

## Instalación

Clonar el repositorio:

```bash
git clone https://github.com/NahuelJnf/proyecto-final-automation-testing-juan-nahuel-ferreyra.git
```

Ingresar a la carpeta:

```bash
cd Proyecto-Final-Automation-Testing
```

Crear entorno virtual:

```bash
python -m venv venv
```

Activar entorno virtual en Windows:

```bash
venv\Scripts\activate
```

Instalar dependencias:

```bash
pip install -r requirements.txt
```

## Ejecución de pruebas

Ejecutar toda la suite:

```bash
python -m pytest -v
```

Ejecutar pruebas UI:

```bash
python -m pytest tests/ui -v
```

Ejecutar pruebas API:

```bash
python -m pytest tests/api -v
```

## Reportes

Al finalizar la ejecución se genera automáticamente:

```text
reports/reporte.html
```

El reporte contiene los resultados, estados y duración de las pruebas.

Las capturas de pantalla de los fallos se almacenan en:

```text
screenshots/
```

Los registros de ejecución se almacenan en:

```text
logs/automation.log
```

## Resultado de ejecución

Última ejecución completa:

- Total de pruebas: 11
- Aprobadas: 11
- Fallidas: 0
- Tiempo de ejecución: 28.20 segundos

## Aplicaciones utilizadas

- UI: SauceDemo
- API: JSONPlaceholder

---

Proyecto desarrollado como entrega final de Automation Testing.
