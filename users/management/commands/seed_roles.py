from django.core.management.base import BaseCommand
from users.models import Role

class Command(BaseCommand):
    help = "Crea roles básicos"
    def handle(self, *args, **kwargs):
        names = ["Administrador","Docente","Secretario","Alumno"]
        for n in names:
            Role.objects.get_or_create(name=n)
        self.stdout.write(self.style.SUCCESS("Roles creados/ya existentes: " + ", ".join(names)))
