import { defineConfig } from "vite";
import react from "@vitejs/plugin-react";

// El servidor de desarrollo reenvía /api y /accounts a Django: cliente y API comparten origen
// (localhost:5173), así funciona la cookie de sesión y no hace falta CORS.
// Sin changeOrigin: Django debe recibir Host: localhost:5173 para que la comprobación CSRF coincida.
export default defineConfig({
  plugins: [react()],
  server: {
    proxy: {
      "/api": "http://127.0.0.1:8000",
      "/accounts": "http://127.0.0.1:8000",
    },
  },
});
