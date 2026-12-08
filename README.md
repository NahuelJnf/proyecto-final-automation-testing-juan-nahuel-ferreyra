
# Proyecto Final - QA Automation Testing

## Descripción

Proyecto de automatización de pruebas QA desarrollado con Python, Selenium WebDriver, Pytest y Requests.

El objetivo es validar funcionalidades de una aplicación web mediante pruebas automatizadas de interfaz (UI) y pruebas de API REST, aplicando buenas prácticas de organización, reutilización y mantenimiento del código.

## Tecnologías utilizadas

- Python 3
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
├── .gitignore
└── README.md
```

## Arquitectura y organización

El proyecto utiliza el patrón Page Object Model (POM) para separar la lógica de interacción con la aplicación de los casos de prueba.

Cada clase representa una página o sección funcional:

- `LoginPage`: gestiona el inicio de sesión y los mensajes de error.
- `InventoryPage`: gestiona el inventario y las operaciones de agregar productos al carrito.
- `CartPage`: gestiona los productos del carrito y el inicio del checkout.
- `CheckoutPage`: gestiona los datos de compra y la confirmación del pedido.

Esta organización permite reutilizar métodos, centralizar localizadores y facilitar el mantenimiento de las pruebas.

## Pruebas UI

Se automatizaron los siguientes escenarios utilizando Selenium WebDriver:

### Inicio de sesión

Se implementó parametrización mediante un archivo CSV con cinco escenarios:

1. Inicio de sesión exitoso.
2. Contraseña incorrecta.
3. Usuario vacío.
4. Contraseña vacía.
5. Usuario inexistente.

### Inventario y compra

También se implementaron pruebas para:

- Visualizar el inventario.
- Verificar la cantidad de productos disponibles.
- Agregar un producto al carrito.
- Quitar un producto del carrito.
- Completar el proceso de compra.

Las pruebas utilizan esperas explícitas de Selenium para sincronizar las interacciones con los elementos de la página.

## Pruebas API

Se utilizó la biblioteca Requests junto con JSONPlaceholder para validar cuatro escenarios:

- **GET:** obtener información de un usuario.
- **POST:** simular la creación de un usuario.
- **DELETE:** simular la eliminación de un usuario.
- **GET negativo:** consultar un usuario inexistente.

Se verifican códigos de estado HTTP, contenido JSON y resultados esperados.

Nota: JSONPlaceholder es una API de prueba. Las operaciones POST y DELETE simulan las respuestas correspondientes y no modifican datos persistentes.

## Funcionalidades del framework

- Page Object Model (POM).
- Datos de prueba parametrizados desde CSV.
- Fixtures de Pytest para la gestión del navegador.
- Esperas explícitas con WebDriverWait.
- Capturas automáticas ante fallos.
- Inclusión de evidencias en el reporte HTML.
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
python -m pip install -r requirements.txt
```

## Ejecución de pruebas

Ejecutar toda la suite:

```bash
python -m pytest
```

Ejecutar solamente las pruebas UI:

```bash
python -m pytest tests/ui -v
```

Ejecutar solamente las pruebas API:

```bash
python -m pytest tests/api -v
```

## Reportes y evidencias

Al ejecutar la suite se genera automáticamente un reporte HTML en:

```text
reports/reporte.html
```

El reporte contiene los resultados, estados y duración de las pruebas.

Cuando una prueba UI falla, el framework intenta guardar una captura de pantalla en:

```text
screenshots/
```

Las evidencias también se incorporan al reporte HTML cuando pueden obtenerse correctamente.

Los registros de ejecución se almacenan en:

```text
logs/automation.log
```

## Resultado de ejecución

Última ejecución completa validada:

- **Total de pruebas:** 13
- **Aprobadas:** 13
- **Fallidas:** 0
- **Tiempo de ejecución:** 36 segundos

Este resultado corresponde a una ejecución local y puede variar según el entorno y las condiciones de ejecución.

## Aplicaciones utilizadas

- **UI:** SauceDemo
- **API:** JSONPlaceholder

---

Proyecto desarrollado como entrega final de Automation Testing.
