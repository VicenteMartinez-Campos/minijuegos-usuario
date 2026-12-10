import { useState } from "react";
import { Route, Routes } from "react-router";
import { useJugador } from "./contexto/JugadorContexto.jsx";

// Página provisional para comprobar que la plantilla funciona: borradla cuando tengáis vuestras páginas.
function Comprobacion() {
  const { perfil, cargando, entrarDesarrollo, salir } = useJugador();
  const [error, setError] = useState("");

  async function entrar() {
    setError("");
    try {
      await entrarDesarrollo("prueba1");
    } catch (e) {
      setError(e.message);
    }
  }

  if (cargando) return <main><p>Cargando...</p></main>;
  return (
    <main>
      <h1>La plantilla funciona</h1>
      {perfil ? (
        <>
          <p>Sesión iniciada. Aura: {perfil.aura}. Apodo: {perfil.apodo || "(sin apodo)"}</p>
          <button type="button" onClick={salir}>Cerrar sesión</button>
        </>
      ) : (
        <>
          <p>Sin sesión.</p>
          <button type="button" onClick={entrar}>Entrada de desarrollo (prueba1)</button>
        </>
      )}
      {error && <p role="alert">{error}</p>}
    </main>
  );
}

export default function App() {
  return (
    <Routes>
      {/* TODO (UT3-P01, Parte C): las siete rutas de la aplicación */}
      <Route path="*" element={<Comprobacion />} />
    </Routes>
  );
}
