import { Link } from "react-router";
import BarraSuperior from "../componentes/BarraSuperior";

export default function NoEncontrada() {
    return (
        <main>
            <BarraSuperior />
            <h1>NoEncontrada</h1>
            <Link to="/">Volver al inicio</Link>
        </main>
    );
}