"""Pruebas de la API. Las de la Parte A fallan hasta que completéis los TODO: python manage.py test juego"""

from django.contrib.auth import get_user_model
from rest_framework.test import APITestCase

from .models import Articulo


class ApiTests(APITestCase):
    def setUp(self):
        datos = [
            (1, "Gorra roja", "cabeza", "basico", 200),
            (2, "Camiseta azul", "cuerpo", "basico", 150),
            (5, "Casco de bronce", "cabeza", "bronce", 400),
            (8, "Corona de plata", "cabeza", "plata", 900),
            (9, "Capa de plata", "cuerpo", "plata", 1200),
        ]
        for id_, nombre, ranura, nivel, precio in datos:
            Articulo.objects.create(id=id_, nombre=nombre, ranura=ranura, nivel=nivel, precio=precio,
                                    imagen=f"img/articulos/{id_}.svg")
        self.usuario = get_user_model().objects.create(username="prueba")

    def entrar(self):
        self.client.force_authenticate(self.usuario)

    # --- Lo que viene hecho ---------------------------------------------------

    def test_perfil_nuevo_con_1000_de_aura(self):
        self.entrar()
        r = self.client.get("/api/yo/")
        self.assertEqual(r.status_code, 200)
        self.assertEqual(r.data["aura"], 1000)
        self.assertEqual(r.data["apodo"], "")
        self.assertTrue(r.data["bonusDisponible"])

    def test_perfil_sin_sesion_403(self):
        self.assertEqual(self.client.get("/api/yo/").status_code, 403)

    def test_apodo_corto_rechazado(self):
        self.entrar()
        r = self.client.patch("/api/yo/", {"apodo": "ab"}, format="json")
        self.assertEqual(r.status_code, 400)
        self.assertIn("apodo", r.data)

    # --- Parte A: lo que completáis vosotros ------------------------------------

    def test_articulos_publicos_ordenados_por_nivel_y_precio(self):
        r = self.client.get("/api/articulos/")
        self.assertEqual(r.status_code, 200)
        self.assertEqual([a["id"] for a in r.data], [2, 1, 5, 8, 9])
        self.assertEqual(set(r.data[0]), {"id", "nombre", "ranura", "nivel", "precio", "imagen"})

    def test_articulos_filtrados_por_ranura(self):
        r = self.client.get("/api/articulos/?ranura=cabeza")
        self.assertEqual(r.status_code, 200)
        self.assertEqual([a["id"] for a in r.data], [1, 5, 8])

    def test_comprar(self):
        self.entrar()
        r = self.client.post("/api/articulos/1/comprar/")
        self.assertEqual(r.status_code, 200)
        self.assertEqual(r.data["aura"], 800)
        self.assertEqual(r.data["inventario"], [1])

    def test_comprar_sin_aura_suficiente(self):
        self.entrar()
        r = self.client.post("/api/articulos/9/comprar/")
        self.assertEqual(r.status_code, 400)
        self.assertEqual(r.data["detail"], "No tienes aura suficiente.")

    def test_comprar_articulo_inexistente_404(self):
        self.entrar()
        self.assertEqual(self.client.post("/api/articulos/999/comprar/").status_code, 404)

    def test_bonus_una_vez_al_dia(self):
        self.entrar()
        r = self.client.post("/api/bonus/")
        self.assertEqual(r.status_code, 200)
        self.assertEqual(r.data["aura"], 1100)
        self.assertFalse(r.data["bonusDisponible"])
        r = self.client.post("/api/bonus/")
        self.assertEqual(r.status_code, 400)
        self.assertEqual(r.data["detail"], "El bonus ya se ha cobrado hoy.")

    def test_bonus_sin_sesion_403(self):
        self.assertEqual(self.client.post("/api/bonus/").status_code, 403)
