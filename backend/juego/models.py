from django.conf import settings
from django.db import models
from django.db.models import Q

RANURAS = [
    ("cabeza", "Cabeza"),
    ("cuerpo", "Cuerpo"),
    ("calzado", "Calzado"),
    ("accesorio", "Accesorio"),
]


class Perfil(models.Model):
    """Datos de juego de cada usuario. Se crea solo al dar de alta al usuario (señal en apps.py)."""

    usuario = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="perfil")
    apodo = models.CharField(max_length=15, blank=True)  # "" hasta el primer acceso
    aura = models.PositiveIntegerField(default=1000)
    aura_max = models.PositiveIntegerField(default=1000)
    ultimo_bonus = models.DateField(null=True, blank=True)

    class Meta:
        verbose_name_plural = "perfiles"
        constraints = [
            # El apodo no se repite, pero puede haber muchos perfiles todavía sin apodo
            models.UniqueConstraint(fields=["apodo"], condition=~Q(apodo=""), name="apodo_unico"),
        ]

    def __str__(self):
        return self.apodo or f"(sin apodo) {self.usuario}"


class Articulo(models.Model):
    class Nivel(models.TextChoices):
        BASICO = "basico", "Básico"
        BRONCE = "bronce", "Bronce"
        PLATA = "plata", "Plata"

    nombre = models.CharField(max_length=60)
    ranura = models.CharField(max_length=10, choices=RANURAS)
    nivel = models.CharField(max_length=10, choices=Nivel.choices)
    precio = models.PositiveIntegerField()
    imagen = models.CharField(max_length=200)  # ruta dentro de public/ del cliente

    class Meta:
        verbose_name = "artículo"

    def __str__(self):
        return self.nombre


class Compra(models.Model):
    perfil = models.ForeignKey(Perfil, on_delete=models.CASCADE, related_name="compras")
    articulo = models.ForeignKey(Articulo, on_delete=models.PROTECT, related_name="compras")
    fecha = models.DateTimeField(auto_now_add=True)

    class Meta:
        constraints = [models.UniqueConstraint(fields=["perfil", "articulo"], name="compra_unica")]


class Equipo(models.Model):
    """Artículo puesto en una ranura del personaje."""

    perfil = models.ForeignKey(Perfil, on_delete=models.CASCADE, related_name="equipo")
    ranura = models.CharField(max_length=10, choices=RANURAS)
    articulo = models.ForeignKey(Articulo, on_delete=models.PROTECT)

    class Meta:
        constraints = [models.UniqueConstraint(fields=["perfil", "ranura"], name="una_cosa_por_ranura")]


class MovimientoAura(models.Model):
    class Motivo(models.TextChoices):
        ALTA = "alta", "Alta"
        BONUS = "bonus", "Bonus diario"
        COMPRA = "compra", "Compra"

    perfil = models.ForeignKey(Perfil, on_delete=models.CASCADE, related_name="movimientos")
    fecha = models.DateTimeField(auto_now_add=True)
    cantidad = models.IntegerField()
    motivo = models.CharField(max_length=10, choices=Motivo.choices)
    descripcion = models.CharField(max_length=100, blank=True)

    class Meta:
        ordering = ["-fecha", "-id"]
        verbose_name = "movimiento de aura"
        verbose_name_plural = "movimientos de aura"
