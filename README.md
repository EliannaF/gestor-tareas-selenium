# Gestor de Tareas – Pruebas automatizadas con Selenium

**Tarea 4 – Pruebas Automatizadas · Programación III · ITLA**
**Estudiante:** Elianna Familia · **Matrícula:** 20240188 · **Profesor:** Kelyn Tejada

## Descripción
Aplicación web de gestión de tareas hecha con HTML, CSS y JavaScript (los datos se guardan en el navegador con `localStorage`). Tiene **inicio de sesión** y un **CRUD de tareas** (crear, ver, editar y eliminar).

Las pruebas automatizadas están escritas con **Selenium WebDriver en Python** y se ejecutan con **pytest**. No se utilizó Selenium IDE.

## Credenciales de prueba
La app usa un usuario fijo (no tiene pantalla de registro):

- **Usuario:** `admin`
- **Contraseña:** `Admin123`

## Requisitos
- Python 3
- Mozilla Firefox
- Librerías: `python -m pip install selenium pytest pytest-html`

## Cómo ejecutar las pruebas
Desde la carpeta principal del proyecto:

```bash
python -m pytest -v --html=reporte/reporte.html --self-contained-html
```

Al terminar se generan:
- `reporte/reporte.html`: reporte HTML con los resultados y las capturas.
- `capturas/`: una captura de pantalla automática por cada prueba.

## Estructura del proyecto
```
├── index.html, login.html      Páginas de la aplicación
├── css/ y js/                  Estilos y lógica de la app
├── tests/
│   ├── conftest.py             Preparación común (navegador, sesión, capturas)
│   ├── helpers.py              Funciones auxiliares
│   ├── test_login.py           Pruebas de inicio de sesión
│   └── test_tareas.py          Pruebas del CRUD de tareas
├── reporte/                    Reporte HTML de ejecución
└── capturas/                   Capturas automáticas
```

## Historias de usuario y pruebas
Las historias están documentadas en Jira con sus criterios de aceptación y de rechazo.

| Historia | Pruebas automatizadas | Tipos |
|---|---|---|
| HU-01 Iniciar sesión | 6 | Camino feliz, negativas, límite |
| HU-02 Validar campos | 2 | Negativas |
| HU-03 Crear tarea | 3 | Camino feliz, límite |
| HU-04 Editar tarea | 3 | Camino feliz, negativas |
| HU-05 Eliminar tarea | 3 | Camino feliz, negativas |

**Total: 17 pruebas.**

## Tablero de Jira
[Ver tablero en Jira](https://itlasprintplan.atlassian.net/jira/software/projects/GDTPS/boards/35/backlog)