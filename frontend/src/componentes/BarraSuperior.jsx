import { useJugador } from "../contexto/JugadorContexto";
import { useNavigate } from "react-router";

export default function BarraSuperior() {
    const { entrarDesarrollo } = useJugador();
    const navigate = useNavigate();

    async function entrar() {
        await entrarDesarrollo("prueba1");
        navigate("/lobby");
    }

    return (
        <main>
            <h1>Barra Superior</h1>
            <button type="button" onClick={entrar}>Lobby</button>
        </main>
    );
}