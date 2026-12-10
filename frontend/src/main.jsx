import { StrictMode } from "react";
import { createRoot } from "react-dom/client";
import { BrowserRouter } from "react-router";
import App from "./App.jsx";
import { JugadorProveedor } from "./contexto/JugadorContexto.jsx";
import "./index.css";
// TODO (UT3-P01, Parte B): importad aquí vuestra hoja de estilos de Diseño de Interfaces Web

createRoot(document.getElementById("root")).render(
  <StrictMode>
    <BrowserRouter>
      <JugadorProveedor>
        <App />
      </JugadorProveedor>
    </BrowserRouter>
  </StrictMode>,
);
