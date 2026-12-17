import { useEffect, useState } from "react";
import BarraSuperior from "../componentes/BarraSuperior";

export default function Tienda() {
    const [perfil, setPerfil] = useState(null);
    cosnt [cargado, setCargado] = useState(true);
    const [articulo, setArticulo] = useState(null);

    useEffect(() => {
        api.obtenerPerfil
        .then(setArticulo)
        .catch(() => setArticulo(null))
        .finally(() => setCargado(false))
    }, []);

    function estado(articulo) {
        if (perfil.inventario.includes(articulo.id)) return "comprado";
        if (articulo.precio > perfil.aura) return "sin-aura";
        return "comprable";
    }

    return (
        <main>
            <BarraSuperior />
            <h1>Tienda</h1>
        </main>
    );
}