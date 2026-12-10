from django.urls import path

from . import views

urlpatterns = [
    path("csrf/", views.csrf),
    path("dev/entrar/", views.dev_entrar),
    path("yo/", views.yo),
    path("salir/", views.salir),
    path("equipar/", views.equipar),
    path("movimientos/", views.movimientos),
    # TODO (UT3-P01, Parte A): las tres rutas de vuestras vistas
    #   articulos/                    -> views.ArticuloLista (vista de clase: .as_view())
    #   articulos/<int:id>/comprar/   -> views.comprar
    #   bonus/                        -> views.bonus
]
