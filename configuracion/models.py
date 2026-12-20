# Define los datos generales del consultorio.
from django.db import models
from django.db.models import Q


# Representa los datos generales del consultorio.
class Consultorio(models.Model):

    # Guarda el nombre del consultorio.
    nombre = models.CharField(
        "nombre del consultorio",
        max_length=150
    )

    direccion = models.TextField(
        "dirección",
        blank=True
    )

    telefono = models.CharField(
        "teléfono",
        max_length=20,
        blank=True
    )

    correo = models.EmailField(
        "correo electrónico",
        blank=True
    )

    # Indica si el consultorio está activo.
    activo = models.BooleanField(
        "activo",
        default=True
    )

    fecha_creacion = models.DateTimeField(
        "fecha de creación",
        auto_now_add=True
    )

    fecha_actualizacion = models.DateTimeField(
        "última actualización",
        auto_now=True
    )

    # Define los nombres visibles y la regla para permitir un solo consultorio activo.
    class Meta:
        verbose_name = "consultorio"
        verbose_name_plural = "consultorios"

        # Evita que existan dos consultorios activos al mismo tiempo.
        constraints = [
            models.UniqueConstraint(
                fields=["activo"],
                condition=Q(activo=True),
                name="un_solo_consultorio_activo"
            )
        ]

    def __str__(self):
        return self.nombre