// Único fichero que llama a fetch. Las rutas son relativas: el proxy de Vite (y Nginx en la UT4) las lleva a Django.

function leerCookie(nombre) {
  const par = document.cookie.split("; ").find((c) => c.startsWith(nombre + "="));
  return par ? decodeURIComponent(par.slice(nombre.length + 1)) : null;
}

async function peticion(ruta, { metodo = "GET", datos } = {}) {
  const opciones = { method: metodo, headers: {}, credentials: "same-origin" };
  if (metodo !== "GET") {
    if (!leerCookie("csrftoken")) await fetch("/api/csrf/", { credentials: "same-origin" });
    opciones.headers["X-CSRFToken"] = leerCookie("csrftoken"); // se lee cada vez: cambia al iniciar sesión
  }
  if (datos !== undefined) {
    opciones.headers["Content-Type"] = "application/json";
    opciones.body = JSON.stringify(datos);
  }

  let respuesta;
  try {
    respuesta = await fetch("/api" + ruta, opciones);
  } catch {
    throw new Error("No se puede conectar con el servidor.");
  }
  if (respuesta.status === 204) return null;
  const cuerpo = await respuesta.json().catch(() => null);

  if (!respuesta.ok) {
    let mensaje = "El servidor ha respondido con el código " + respuesta.status + ".";
    if (respuesta.status >= 500) mensaje = "No se puede conectar con el servidor.";
    if (cuerpo?.detail) mensaje = cuerpo.detail;
    if (cuerpo?.apodo) mensaje = cuerpo.apodo.join(" ");
    const error = new Error(mensaje);
    error.estado = respuesta.status;
    throw error;
  }
  return cuerpo;
}

export const obtenerPerfil = () => peticion("/yo/");
export const entrarDesarrollo = (usuario) => peticion("/dev/entrar/", { metodo: "POST", datos: { usuario } });
export const cambiarApodo = (apodo) => peticion("/yo/", { metodo: "PATCH", datos: { apodo } });
export const borrarCuenta = () => peticion("/yo/", { metodo: "DELETE" });
export const salir = () => peticion("/salir/", { metodo: "POST" });
export const cobrarBonus = () => peticion("/bonus/", { metodo: "POST" });
export const obtenerArticulos = () => peticion("/articulos/");
export const comprarArticulo = (id) => peticion("/articulos/" + id + "/comprar/", { metodo: "POST" });
export const equiparArticulo = (ranura, articulo) =>
  peticion("/equipar/", { metodo: "POST", datos: { ranura, articulo } });
export const obtenerMovimientos = () => peticion("/movimientos/");
