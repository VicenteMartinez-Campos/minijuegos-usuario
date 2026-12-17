import { useState } from "react";
import { Route, Routes } from "react-router";
import { useJugador } from "./contexto/JugadorContexto.jsx";
import RutaProtegida from "./componentes/RutaProtegida.jsx";
import Bienvenida from "./paginas/Bienvenida.jsx";
import Lobby from "./paginas/Lobby.jsx";
import NoEncontrada from "./paginas/NoEncontrada.jsx";
import Configuracion from "./paginas/Configuracion.jsx";
import Personaje from "./paginas/Personaje.jsx";
import PrimerAcceso from "./paginas/PrimerAcceso.jsx";
import Tienda from "./paginas/Tienda.jsx";

export default function App() {
  return (
    <Routes>
      <Route path="/" element={<Bienvenida />} />
      <Route path="/lobby" element={<RutaProtegida><Lobby /></RutaProtegida>} />
      <Route path="/bienvenida" element={<RutaProtegida><Bienvenida /></RutaProtegida>} />
      <Route path="/personaje" element={<RutaProtegida><Personaje /></RutaProtegida>} />
      <Route path="/tienda" element={<RutaProtegida><Tienda /></RutaProtegida>} />
      <Route path="/configuracion" element={<RutaProtegida><Configuracion /></RutaProtegida>} />
      <Route path="/primeracceso" element={<RutaProtegida><PrimerAcceso /></RutaProtegida>} />
      <Route path="*" element={<NoEncontrada />} />
    </Routes>
  );
}
