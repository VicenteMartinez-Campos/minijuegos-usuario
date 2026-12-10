from rest_framework.response import Response
from rest_framework.views import exception_handler

from .servicios import ReglaIncumplida


def manejador(exc, context):
    """Convierte una regla incumplida en una respuesta 400 {"detail": "mensaje"}."""
    if isinstance(exc, ReglaIncumplida):
        return Response({"detail": str(exc)}, status=400)
    return exception_handler(exc, context)
