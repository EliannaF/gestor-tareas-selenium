from pathlib import Path
import pytest
from selenium import webdriver
from pytest_html import extras
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# Carpeta principal del proyecto (la que contiene login.html)
RAIZ = Path(__file__).resolve().parent.parent
CAPTURAS = RAIZ / "capturas"


@pytest.fixture
def driver():
    navegador = webdriver.Firefox()   # abre Firefox
    navegador.implicitly_wait(5)      # espera hasta 5 s a que aparezcan los elementos
    yield navegador                   # aquí corre la prueba
    navegador.quit()                  # al terminar, cierra Firefox


@pytest.fixture
def url_login():
    return (RAIZ / "login.html").as_uri()   # dirección de login.html


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Se ejecuta al terminar cada prueba: toma captura y la agrega al reporte."""
    resultado = yield
    reporte = resultado.get_result()

    if reporte.when == "call":                    # solo cuando corre la prueba en sí
        navegador = item.funcargs.get("driver")
        if navegador:
            CAPTURAS.mkdir(exist_ok=True)
            navegador.save_screenshot(str(CAPTURAS / f"{item.name}.png"))   # guarda el archivo
            lista = getattr(reporte, "extras", [])
            lista.append(extras.image(navegador.get_screenshot_as_base64()))  # lo pega en el reporte
            reporte.extras = lista


@pytest.fixture
def url_index():
    return (RAIZ / "index.html").as_uri()   # dirección de index.html    

@pytest.fixture
def app(driver, url_login):
    """Entrega el navegador con la sesión ya iniciada, parado en la lista de tareas."""
    driver.get(url_login)
    driver.find_element(By.ID, "usuario").send_keys("admin")
    driver.find_element(By.ID, "clave").send_keys("Admin123")
    driver.find_element(By.ID, "btn-login").click()
    WebDriverWait(driver, 5).until(EC.url_contains("index.html"))
    return driver    