import BarraSuperior from "../componentes/BarraSuperior";
import { useJugador } from "../contexto/JugadorContexto";
import { useNavigate } from "react-router";

export default function Bienvenida() {
    const { entrarDesarrollo } = useJugador();
    const navigate = useNavigate();

    async function entrar() {
        await entrarDesarrollo("prueba1");
        navigate("/lobby");
    }

    return (
        <main>
            <BarraSuperior />
            <h1>Bienvenida</h1>
            <button type="button" onClick={entrar}>Entrada de desarrollo (prueba1)</button>
        </main>
    );
}