"""Reglas del aura. El aura solo cambia aquí, siempre dentro de una transacción y dejando un movimiento."""

from django.db import transaction
from django.utils import timezone

from .models import Compra, Equipo, MovimientoAura, Perfil

AURA_INICIAL = 1000
BONUS_DIARIO = 100


class ReglaIncumplida(Exception):
    """Operación rechazada por una regla del juego. La API la convierte en 400 con el mensaje."""


def dar_alta(usuario):
    """Crea el perfil de un usuario nuevo con el aura inicial."""
    with transaction.atomic():
        perfil = Perfil.objects.create(usuario=usuario, aura=AURA_INICIAL, aura_max=AURA_INICIAL)
        MovimientoAura.objects.create(perfil=perfil, cantidad=AURA_INICIAL, motivo=MovimientoAura.Motivo.ALTA,
                                      descripcion="Aura inicial")
    return perfil


def _bloquear(perfil):
    # select_for_update evita que dos peticiones a la vez gasten la misma aura
    return Perfil.objects.select_for_update().get(pk=perfil.pk)


@transaction.atomic
def comprar(perfil, articulo):
    perfil = _bloquear(perfil)
    if Compra.objects.filter(perfil=perfil, articulo=articulo).exists():
        raise ReglaIncumplida("Ya tienes este artículo.")
    if articulo.precio > perfil.aura:
        raise ReglaIncumplida("No tienes aura suficiente.")
    perfil.aura -= articulo.precio
    perfil.save(update_fields=["aura"])
    Compra.objects.create(perfil=perfil, articulo=articulo)
    MovimientoAura.objects.create(perfil=perfil, cantidad=-articulo.precio, motivo=MovimientoAura.Motivo.COMPRA,
                                  descripcion=articulo.nombre)
    return perfil


@transaction.atomic
def cobrar_bonus(perfil):
    perfil = _bloquear(perfil)
    hoy = timezone.localdate()  # día natural en Europe/Madrid
    if perfil.ultimo_bonus == hoy:
        raise ReglaIncumplida("El bonus ya se ha cobrado hoy.")
    perfil.aura += BONUS_DIARIO
    perfil.aura_max = max(perfil.aura_max, perfil.aura)
    perfil.ultimo_bonus = hoy
    perfil.save(update_fields=["aura", "aura_max", "ultimo_bonus"])
    MovimientoAura.objects.create(perfil=perfil, cantidad=BONUS_DIARIO, motivo=MovimientoAura.Motivo.BONUS,
                                  descripcion="Bonus diario")
    return perfil


@transaction.atomic
def equipar(perfil, ranura, articulo):
    """Pone un artículo comprado en su ranura; con articulo=None, deja la ranura vacía."""
    if articulo is None:
        Equipo.objects.filter(perfil=perfil, ranura=ranura).delete()
        return perfil
    if articulo.ranura != ranura:
        raise ReglaIncumplida("Ese artículo no es de esa ranura.")
    if not Compra.objects.filter(perfil=perfil, articulo=articulo).exists():
        raise ReglaIncumplida("No has comprado ese artículo.")
    Equipo.objects.update_or_create(perfil=perfil, ranura=ranura, defaults={"articulo": articulo})
    return perfil
