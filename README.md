# Proyecto Final - QA Automation Testing

## Descripción

Proyecto de automatización de pruebas QA desarrollado con Python, Selenium WebDriver, Pytest y Requests.

El objetivo es validar funcionalidades de una aplicación web mediante pruebas automatizadas de interfaz (UI) y pruebas de API REST, aplicando buenas prácticas de organización, reutilización y mantenimiento del código.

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
proyecto-final-automation-testing-juan-nahuel-ferreyra/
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

Se automatizaron los siguientes escenarios utilizando Selenium WebDriver y el patrón de diseño Page Object Model (POM):

- Login parametrizado mediante archivo CSV.
- Visualización del inventario.
- Agregar productos al carrito.
- Quitar productos del carrito.
- Completar el proceso de compra.
- Validación de escenarios positivos y negativos de inicio de sesión.

## Pruebas API

Se utilizó la biblioteca Requests junto con JSONPlaceholder para validar los siguientes endpoints:

- **GET:** obtener información de un usuario.
- **POST:** simular la creación de un usuario.
- **DELETE:** simular la eliminación de un usuario.
- **GET negativo:** consultar un usuario inexistente.

Se verifican códigos de estado HTTP, contenido JSON y resultados esperados.

Nota: JSONPlaceholder es una API de prueba; las operaciones POST y DELETE son simuladas y no modifican datos persistentes.

## Funcionalidades del framework

- Page Object Model (POM).
- Datos de prueba parametrizados desde CSV.
- Capturas automáticas ante fallos.
- Generación de reportes HTML.
- Registro de eventos mediante logging.
- Organización modular de pruebas.
- Configuración centralizada mediante Pytest.

## Instalación

### 1. Clonar el repositorio

```bash
git clone https://github.com/NahuelJnf/proyecto-final-automation-testing-juan-nahuel-ferreyra.git
```

### 2. Ingresar a la carpeta del proyecto

```bash
cd proyecto-final-automation-testing-juan-nahuel-ferreyra
```

### 3. Crear el entorno virtual

```bash
python -m venv venv
```

### 4. Activar el entorno virtual en Windows

```powershell
venv\Scripts\activate
```

### 5. Instalar las dependencias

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

## Reportes y evidencias

Al finalizar la ejecución se genera automáticamente el reporte HTML:

```text
reports/reporte.html
```

El reporte contiene los resultados, estados y duración de las pruebas.

Las capturas de pantalla generadas ante fallos se almacenan en:

```text
screenshots/
```

Los registros de ejecución se almacenan en:

```text
logs/automation.log
```

## Resultado de ejecución

Última ejecución completa validada:

- **Total de pruebas:** 11
- **Aprobadas:** 11
- **Fallidas:** 0
- **Tiempo de ejecución:** 28.20 segundos

## Aplicaciones utilizadas

- **UI:** SauceDemo
- **API:** JSONPlaceholder

---

Proyecto desarrollado como entrega final de Automation Testing.