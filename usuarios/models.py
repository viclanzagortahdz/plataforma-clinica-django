# Define las cuentas de acceso y los datos adicionales del médico.
from django.conf import settings
from django.contrib.auth.models import AbstractUser
from django.db import models


# Extiende el usuario de Django para agregar los roles de la plataforma.
class Usuario(AbstractUser):

    # Define los dos roles que se utilizan en el sistema.
    class Rol(models.TextChoices):
        MEDICO = "MEDICO", "Médico"
        RECEPCIONISTA = "RECEPCIONISTA", "Recepcionista"

    # Guarda el correo y exige que no se repita entre usuarios.
    email = models.EmailField(
        "correo electrónico",
        unique=True
    )

    # Guarda si la cuenta pertenece al médico o al recepcionista.
    rol = models.CharField(
        "rol",
        max_length=20,
        choices=Rol.choices,
        blank=True,
        null=True
    )

    # Define el texto que identifica al usuario en listados y relaciones.
    def __str__(self):
        nombre = self.get_full_name()

        if not nombre:
            nombre = self.username

        if self.rol:
            return f"{nombre} - {self.get_rol_display()}"

        return nombre


# Guarda los datos profesionales adicionales del médico.
class PerfilMedico(models.Model):

    # Relaciona un perfil médico con una sola cuenta de usuario.
    usuario = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="perfil_medico",
        limit_choices_to={"rol": "MEDICO"}
    )

    cedula_profesional = models.CharField(
        "cédula profesional",
        max_length=20,
        unique=True
    )

    especialidad = models.CharField(
        "especialidad",
        max_length=100,
        blank=True
    )

    telefono = models.CharField(
        "teléfono",
        max_length=15,
        blank=True
    )

    def __str__(self):
        nombre = self.usuario.get_full_name()

        if not nombre:
            nombre = self.usuario.username

        return f"Dr(a). {nombre} - Cédula: {self.cedula_profesional}"