from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

#--una función propia que agrupa tres pasos repetidos. Así no tengo que copiar las mismas líneas en cada prueba.
def iniciar_sesion(driver, usuario, clave):
    """Escribe usuario y contraseña y presiona el botón (se reutiliza en varias pruebas)."""
    driver.find_element(By.ID, "usuario").send_keys(usuario)
    driver.find_element(By.ID, "clave").send_keys(clave)
    driver.find_element(By.ID, "btn-login").click()


# ---------- CAMINO FELIZ ----------
def test_login_correcto(driver, url_login):
    driver.get(url_login)
    iniciar_sesion(driver, "admin", "Admin123")

    WebDriverWait(driver, 5).until(EC.url_contains("index.html"))
    assert "index.html" in driver.current_url


# ---------- PRUEBAS NEGATIVAS ----------
def test_login_clave_incorrecta(driver, url_login):
    driver.get(url_login)
    iniciar_sesion(driver, "admin", "claveMala")

    mensaje = driver.find_element(By.ID, "mensaje-login").text
    assert mensaje == "Usuario o contraseña incorrectos."
    assert "login.html" in driver.current_url


def test_login_usuario_inexistente(driver, url_login):
    driver.get(url_login)
    iniciar_sesion(driver, "otroUsuario", "Admin123")

    mensaje = driver.find_element(By.ID, "mensaje-login").text
    assert mensaje == "Usuario o contraseña incorrectos."
    assert "login.html" in driver.current_url


def test_login_campos_vacios(driver, url_login):
    driver.get(url_login)
    iniciar_sesion(driver, "", "")

    mensaje = driver.find_element(By.ID, "mensaje-login").text
    assert mensaje == "Debes completar usuario y contraseña."
    assert "login.html" in driver.current_url


def test_acceso_sin_sesion(driver, url_index):
    driver.get(url_index)   # intenta entrar directo a la app sin iniciar sesión

    WebDriverWait(driver, 5).until(EC.url_contains("login.html"))
    assert "login.html" in driver.current_url


# ---------- PRUEBA DE LÍMITES ----------
def test_login_limite_longitud_usuario(driver, url_login):
    driver.get(url_login)
    campo = driver.find_element(By.ID, "usuario")
    campo.send_keys("a" * 25)   # intenta escribir 25 caracteres

    assert len(campo.get_attribute("value")) == 20   # el límite es 20