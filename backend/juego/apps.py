from django.apps import AppConfig
from django.conf import settings
from django.db.models.signals import post_save


def crear_perfil(sender, instance, created, **kwargs):
    if created:
        from .servicios import dar_alta

        dar_alta(instance)


class JuegoConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    name = "juego"

    def ready(self):
        # Cada usuario nuevo (con Google, con la entrada de desarrollo o desde el panel) recibe su perfil
        post_save.connect(crear_perfil, sender=settings.AUTH_USER_MODEL, dispatch_uid="crear_perfil")
