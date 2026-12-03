from selenium.webdriver.common.by import By


def agregar_tarea(driver, texto):
    """Escribe en el campo y presiona 'Agregar'."""
    driver.find_element(By.ID, "texto").send_keys(texto)
    driver.find_element(By.CSS_SELECTOR, "#formulario button[type='submit']").click()


def texto_lista(driver):
    """Todo el texto que se ve dentro de la lista de tareas."""
    return driver.find_element(By.ID, "lista").text


def cantidad_tareas(driver):
    """Cuenta las tareas contando sus botones 'Eliminar' (cada tarea tiene uno)."""
    return len(driver.find_elements(By.XPATH, "//ul[@id='lista']//button[text()='Eliminar']"))

def clic_boton(driver, nombre):
    """Hace clic en el botón 'Editar' o 'Eliminar' de la primera tarea de la lista."""
    driver.find_element(By.XPATH, f"//ul[@id='lista']//button[text()='{nombre}']").click()