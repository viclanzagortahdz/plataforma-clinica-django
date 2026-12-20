# Define los datos de una cita y las reglas que debe respetar.
from django.conf import settings
from django.db import models
from django.db.models import Q

from pacientes.models import Paciente
from usuarios.models import PerfilMedico


# Representa una cita agendada para un paciente y un médico.
class Cita(models.Model):

    # Define los estados que puede tener una cita.
    class Estado(models.TextChoices):
        PROGRAMADA = "PROGRAMADA", "Programada"
        ATENDIDA = "ATENDIDA", "Atendida"
        CANCELADA = "CANCELADA", "Cancelada"
        NO_ASISTIO = "NO_ASISTIO", "No asistió"

    # Relaciona la cita con el paciente correspondiente.
    paciente = models.ForeignKey(
        Paciente,
        on_delete=models.PROTECT,
        related_name="citas",
        verbose_name="paciente"
    )

    # Relaciona la cita con el perfil del médico.
    medico = models.ForeignKey(
        PerfilMedico,
        on_delete=models.PROTECT,
        related_name="citas",
        verbose_name="médico"
    )

    # Guarda el día de la cita.
    fecha = models.DateField(
        "fecha"
    )

    hora = models.TimeField(
        "hora"
    )

    motivo = models.CharField(
        "motivo",
        max_length=255
    )

    # Guarda el estado actual usando las opciones definidas arriba.
    estado = models.CharField(
        "estado",
        max_length=20,
        choices=Estado.choices,
        default=Estado.PROGRAMADA
    )

    observaciones = models.TextField(
        "observaciones",
        blank=True
    )

    # Registra qué usuario creó la cita.
    creado_por = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
        related_name="citas_creadas",
        verbose_name="creada por"
    )

    fecha_creacion = models.DateTimeField(
        "fecha de creación",
        auto_now_add=True
    )

    fecha_actualizacion = models.DateTimeField(
        "última actualización",
        auto_now=True
    )

    # Define el orden, nombres y reglas adicionales de la tabla.
    class Meta:
        verbose_name = "cita"
        verbose_name_plural = "citas"
        ordering = ["fecha", "hora"]

        # Evita que un médico tenga dos citas activas en la misma fecha y hora.
        constraints = [
            models.UniqueConstraint(
                fields=["medico", "fecha", "hora"],
                condition=~Q(estado="CANCELADA"),
                name="cita_unica_medico_fecha_hora_activa"
            )
        ]

        # Facilita las búsquedas por fecha y estado.
        indexes = [
            models.Index(
                fields=["fecha", "estado"],
                name="idx_cita_fecha_estado"
            ),
        ]

    # Intenta representar la cita con paciente, fecha y hora; las comas del return hacen que el resultado sea una tupla.
    def __str__(self):
        return (
            f"{self.paciente.nombre_completo} - ",
            f"{self.fecha:%d/%m/%Y} ",
            f"{self.hora:%H:%M}",
        )