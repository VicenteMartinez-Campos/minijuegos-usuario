from django.contrib import admin

from .models import Articulo, Compra, Equipo, MovimientoAura, Perfil


@admin.register(Perfil)
class PerfilAdmin(admin.ModelAdmin):
    list_display = ["apodo", "usuario", "aura", "aura_max", "ultimo_bonus"]
    search_fields = ["apodo", "usuario__username", "usuario__email"]


@admin.register(Articulo)
class ArticuloAdmin(admin.ModelAdmin):
    list_display = ["id", "nombre", "ranura", "nivel", "precio"]
    list_filter = ["ranura", "nivel"]


@admin.register(Compra)
class CompraAdmin(admin.ModelAdmin):
    list_display = ["perfil", "articulo", "fecha"]


@admin.register(Equipo)
class EquipoAdmin(admin.ModelAdmin):
    list_display = ["perfil", "ranura", "articulo"]


@admin.register(MovimientoAura)
class MovimientoAuraAdmin(admin.ModelAdmin):
    list_display = ["perfil", "fecha", "cantidad", "motivo", "descripcion"]
    list_filter = ["motivo"]
