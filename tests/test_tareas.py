from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from helpers import agregar_tarea, texto_lista, cantidad_tareas, clic_boton


# ---------- HU-02: VALIDAR CAMPOS ----------
def test_validar_tarea_vacia(app):
    agregar_tarea(app, "")

    assert app.find_element(By.ID, "mensaje").text == "La tarea no puede estar vacía."
    assert cantidad_tareas(app) == 0


def test_validar_tarea_solo_espacios(app):
    agregar_tarea(app, "     ")

    assert app.find_element(By.ID, "mensaje").text == "La tarea no puede estar vacía."
    assert cantidad_tareas(app) == 0


# ---------- HU-03: CREAR TAREA ----------
def test_crear_tarea(app):
    agregar_tarea(app, "Estudiar Selenium")

    assert "Estudiar Selenium" in texto_lista(app)
    assert cantidad_tareas(app) == 1


def test_crear_tarea_persiste_al_recargar(app):
    agregar_tarea(app, "Tarea que no se pierde")
    app.refresh()   # recarga la página

    assert "Tarea que no se pierde" in texto_lista(app)


# ---------- LÍMITE: tarea de un solo carácter ----------
def test_crear_tarea_un_caracter(app):
    agregar_tarea(app, "a")

    assert cantidad_tareas(app) == 1

    # ---------- HU-04: EDITAR TAREA ----------
def test_editar_tarea(app):
    agregar_tarea(app, "Nombre original")
    clic_boton(app, "Editar")

    alerta = WebDriverWait(app, 5).until(EC.alert_is_present())
    alerta.send_keys("Nombre nuevo")
    alerta.accept()

    assert "Nombre nuevo" in texto_lista(app)
    assert "Nombre original" not in texto_lista(app)


def test_editar_tarea_cancelar(app):
    agregar_tarea(app, "Nombre original")
    clic_boton(app, "Editar")

    alerta = WebDriverWait(app, 5).until(EC.alert_is_present())
    alerta.dismiss()   # presiona Cancelar

    assert "Nombre original" in texto_lista(app)


def test_editar_tarea_vacia(app):
    agregar_tarea(app, "Nombre original")
    clic_boton(app, "Editar")

    alerta = WebDriverWait(app, 5).until(EC.alert_is_present())
    alerta.send_keys(" ")      # solo un espacio
    alerta.accept()

    error = WebDriverWait(app, 5).until(EC.alert_is_present())   # segunda alerta: el error
    assert error.text == "La tarea no puede estar vacía."
    error.accept()

    assert "Nombre original" in texto_lista(app)


# ---------- HU-05: ELIMINAR TAREA ----------
def test_eliminar_tarea(app):
    agregar_tarea(app, "Tarea para borrar")
    clic_boton(app, "Eliminar")

    alerta = WebDriverWait(app, 5).until(EC.alert_is_present())
    assert alerta.text == "¿Eliminar esta tarea?"
    alerta.accept()

    assert cantidad_tareas(app) == 0


def test_eliminar_tarea_cancelar(app):
    agregar_tarea(app, "Tarea que se queda")
    clic_boton(app, "Eliminar")

    alerta = WebDriverWait(app, 5).until(EC.alert_is_present())
    alerta.dismiss()   # presiona Cancelar

    assert cantidad_tareas(app) == 1


def test_eliminar_tarea_no_vuelve_al_recargar(app):
    agregar_tarea(app, "Tarea para borrar")
    clic_boton(app, "Eliminar")

    alerta = WebDriverWait(app, 5).until(EC.alert_is_present())
    alerta.accept()
    app.refresh()

    assert cantidad_tareas(app) == 0