import re
from datetime import datetime, time, timedelta

from django.utils import timezone
from rest_framework import serializers

from .models import Articulo, MovimientoAura, Perfil

RANURAS = ["cabeza", "cuerpo", "calzado", "accesorio"]


class PerfilSerializer(serializers.Serializer):
    """Perfil del jugador con los nombres que usa el cliente (auraMax, bonusDisponible...)."""

    def to_representation(self, perfil):
        hoy = timezone.localdate()
        disponible = perfil.ultimo_bonus != hoy
        proximo = None
        if not disponible:
            manana = datetime.combine(hoy + timedelta(days=1), time.min)
            proximo = timezone.make_aware(manana).isoformat()
        equipado = {ranura: None for ranura in RANURAS}
        for equipo in perfil.equipo.all():
            equipado[equipo.ranura] = equipo.articulo_id
        return {
            "apodo": perfil.apodo,
            "aura": perfil.aura,
            "auraMax": perfil.aura_max,
            "inventario": sorted(perfil.compras.values_list("articulo_id", flat=True)),
            "equipado": equipado,
            "bonusDisponible": disponible,
            "proximoBonus": proximo,
        }


class ApodoSerializer(serializers.Serializer):
    apodo = serializers.CharField(max_length=50, trim_whitespace=True)

    def validate_apodo(self, apodo):
        if not 3 <= len(apodo) <= 15:
            raise serializers.ValidationError("El apodo debe tener entre 3 y 15 caracteres.")
        if not re.fullmatch(r"[A-Za-z0-9_]+", apodo):
            raise serializers.ValidationError("El apodo solo puede tener letras, números y guion bajo.")
        repetido = Perfil.objects.filter(apodo__iexact=apodo).exclude(pk=self.context["perfil"].pk)
        if repetido.exists():
            raise serializers.ValidationError("Ese apodo ya está en uso.")
        return apodo


class MovimientoSerializer(serializers.ModelSerializer):
    class Meta:
        model = MovimientoAura
        fields = ["fecha", "cantidad", "motivo", "descripcion"]


# TODO (UT3-P01, Parte A): serializer de los artículos con los campos
# "id", "nombre", "ranura", "nivel", "precio" e "imagen".
class ArticuloSerializer(serializers.ModelSerializer):
    class Meta:
        model = Articulo
        fields = []  # TODO: escribid aquí la lista de campos
