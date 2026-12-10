import { createContext, useContext, useEffect, useState } from "react";
import * as api from "../api/cliente.js";

// El perfil del jugador se guarda aquí, una sola vez, y lo leen todas las pantallas con useJugador().
const JugadorContexto = createContext(null);

export function JugadorProveedor({ children }) {
  const [perfil, setPerfil] = useState(null); // null: sin sesión
  const [cargando, setCargando] = useState(true);

  // Al arrancar, pregunta a la API si ya hay sesión (la cookie la guarda el navegador)
  useEffect(() => {
    api.obtenerPerfil()
      .then(setPerfil)
      .catch(() => setPerfil(null))
      .finally(() => setCargando(false));
  }, []);

  // Guarda el perfil que devuelve la API (el aura la calcula el servidor).
  async function guardar(operacion) {
    try {
      const nuevo = await operacion();
      setPerfil(nuevo);
      return nuevo;
    } catch (error) {
      if (error.estado === 401 || error.estado === 403) setPerfil(null);
      throw error;
    }
  }

  async function cerrar(operacion) {
    await operacion();
    setPerfil(null);
  }

  const valor = {
    perfil,
    cargando,
    entrarDesarrollo: (usuario) => guardar(() => api.entrarDesarrollo(usuario)),
    cambiarApodo: (apodo) => guardar(() => api.cambiarApodo(apodo)),
    cobrarBonus: () => guardar(api.cobrarBonus),
    comprar: (id) => guardar(() => api.comprarArticulo(id)),
    equipar: (ranura, id) => guardar(() => api.equiparArticulo(ranura, id)),
    salir: () => cerrar(api.salir),
    borrarCuenta: () => cerrar(api.borrarCuenta),
  };

  return <JugadorContexto value={valor}>{children}</JugadorContexto>;
}

export function useJugador() {
  return useContext(JugadorContexto);
}
