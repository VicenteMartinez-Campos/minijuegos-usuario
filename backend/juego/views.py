import re

from django.conf import settings
from django.contrib.auth import get_user_model, login, logout
from django.http import Http404
from django.shortcuts import get_object_or_404
from django.views.decorators.csrf import ensure_csrf_cookie
from rest_framework import generics, status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny
from rest_framework.response import Response

from . import servicios
from .models import Articulo
from .serializers import ApodoSerializer, ArticuloSerializer, MovimientoSerializer, PerfilSerializer

# ---------------------------------------------------------------------------
# Vistas que vienen hechas (no las cambiéis)
# ---------------------------------------------------------------------------


@api_view(["GET"])
@permission_classes([AllowAny])
@ensure_csrf_cookie
def csrf(request):
    """Deja en el navegador la cookie csrftoken, que el cliente envía en la cabecera X-CSRFToken."""
    return Response(status=status.HTTP_204_NO_CONTENT)


@api_view(["POST"])
@permission_classes([AllowAny])
def dev_entrar(request):
    """Entrada de desarrollo, sin Google. Solo existe con DJANGO_DEBUG=1."""
    if not settings.DEBUG:
        raise Http404
    nombre = str(request.data.get("usuario", "")).strip()
    if not re.fullmatch(r"[A-Za-z0-9_]{3,30}", nombre):
        return Response({"detail": "Usuario no válido (de 3 a 30 letras, números o guion bajo)."}, status=400)
    usuario, _ = get_user_model().objects.get_or_create(username="dev_" + nombre)
    login(request, usuario, backend="django.contrib.auth.backends.ModelBackend")
    return Response(PerfilSerializer(usuario.perfil).data)


@api_view(["GET", "PATCH", "DELETE"])
def yo(request):
    perfil = request.user.perfil
    if request.method == "PATCH":
        datos = ApodoSerializer(data=request.data, context={"perfil": perfil})
        datos.is_valid(raise_exception=True)
        perfil.apodo = datos.validated_data["apodo"]
        perfil.save(update_fields=["apodo"])
    elif request.method == "DELETE":
        usuario = request.user
        logout(request)
        usuario.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
    return Response(PerfilSerializer(perfil).data)


@api_view(["POST"])
def salir(request):
    logout(request)
    return Response(status=status.HTTP_204_NO_CONTENT)


@api_view(["POST"])
def equipar(request):
    ranura = request.data.get("ranura")
    if ranura not in ["cabeza", "cuerpo", "calzado", "accesorio"]:
        return Response({"detail": "Ranura no válida."}, status=400)
    id_articulo = request.data.get("articulo")
    articulo = None if id_articulo is None else get_object_or_404(Articulo, id=id_articulo)
    perfil = servicios.equipar(request.user.perfil, ranura, articulo)
    return Response(PerfilSerializer(perfil).data)


@api_view(["GET"])
def movimientos(request):
    lista = request.user.perfil.movimientos.all()
    return Response(MovimientoSerializer(lista, many=True).data)


# ---------------------------------------------------------------------------
# Vistas que completáis vosotros (UT3-P01, Parte A)
# ---------------------------------------------------------------------------


class ArticuloLista(generics.ListAPIView):
    """Lista pública de artículos, ordenada por nivel y precio. Admite ?ranura=cabeza."""

    serializer_class = ArticuloSerializer
    permission_classes = [AllowAny]

    def get_queryset(self):
        articulos = Articulo.objects.order_by("nivel", "precio")
        ranura = self.request.query_params.get("ranura")
        # TODO: si hay ranura, filtrad por ella
        return articulos


# TODO: vista comprar (POST /api/articulos/<id>/comprar/).
# Busca el artículo (404 si no existe), llama a servicios.comprar(request.user.perfil, articulo)
# y devuelve Response(PerfilSerializer(perfil).data).


# TODO: vista bonus (POST /api/bonus/).
# Igual que comprar, pero con servicios.cobrar_bonus(request.user.perfil).
