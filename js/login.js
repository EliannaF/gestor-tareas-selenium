// Usuario fijo de la aplicación
const USUARIO_VALIDO = "admin";
const CLAVE_VALIDA = "Admin123";

const formLogin = document.getElementById("form-login");
const mensajeLogin = document.getElementById("mensaje-login");

formLogin.addEventListener("submit", function (evento) {
  evento.preventDefault(); // evita que la página se recargue

  const usuario = document.getElementById("usuario").value.trim();
  const clave = document.getElementById("clave").value;

  if (usuario === "" || clave === "") {
    mensajeLogin.textContent = "Debes completar usuario y contraseña.";
    return;
  }

  if (usuario === USUARIO_VALIDO && clave === CLAVE_VALIDA) {
    sessionStorage.setItem("sesionActiva", "true");
    window.location.href = "index.html";
  } else {
    mensajeLogin.textContent = "Usuario o contraseña incorrectos.";
  }
});