import json
from pathlib import Path

from django.core.management.base import BaseCommand, CommandError

from juego.models import Articulo


class Command(BaseCommand):
    help = "Carga (o actualiza por id) los artículos de un fichero JSON"

    def add_arguments(self, parser):
        parser.add_argument("ruta", help="Fichero JSON con una lista de artículos")

    def handle(self, *args, **options):
        ruta = Path(options["ruta"])
        if not ruta.exists():
            raise CommandError(f"No existe el fichero {ruta}")
        articulos = json.loads(ruta.read_text(encoding="utf-8"))
        for datos in articulos:
            Articulo.objects.update_or_create(
                id=datos["id"],
                defaults={campo: datos[campo] for campo in ["nombre", "ranura", "nivel", "precio", "imagen"]},
            )
        self.stdout.write(self.style.SUCCESS(f"Cargados {len(articulos)} artículos"))
