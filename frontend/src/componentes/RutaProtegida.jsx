import { Navigate } from "react-router";
import { useJugador } from "../contexto/JugadorContexto.jsx";

// Envuelve las páginas que necesitan sesión: sin sesión, lleva a la bienvenida.
export default function RutaProtegida({ children }) {
  const { perfil, cargando } = useJugador();
  if (cargando) return <p>Cargando...</p>;
  if (!perfil) return <Navigate to="/" replace />;
  return children;
}
