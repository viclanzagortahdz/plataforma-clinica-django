# Define las consultas médicas, signos vitales, diagnósticos y tratamientos.
#Se define la estructura de los datos

from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import models
from django.db.models import Q
from django.utils import timezone

from pacientes.models import ExpedienteClinico
from usuarios.models import PerfilMedico


# Representa una atención médica vinculada con un expediente y un médico.
class Consulta(models.Model):

    # Relaciona cada consulta con el expediente clínico del paciente.
    expediente = models.ForeignKey(
        ExpedienteClinico,
        on_delete=models.PROTECT,
        related_name="consultas",
        verbose_name="expediente clínico"
    )

    # Indica qué médico realizó la consulta.
    medico = models.ForeignKey(
        PerfilMedico,
        on_delete=models.PROTECT,
        related_name="consultas",
        verbose_name="médico"
    )

    fecha_hora = models.DateTimeField(
        "fecha y hora de consulta",
        default=timezone.now
    )

    motivo_consulta = models.TextField(
        "motivo de consulta"
    )

    sintomas = models.TextField(
        "síntomas",
        blank=True
    )

    exploracion_fisica = models.TextField(
        "exploración física",
        blank=True
    )

    observaciones = models.TextField(
        "observaciones",
        blank=True
    )

    fecha_creacion = models.DateTimeField(
        "fecha de registro",
        auto_now_add=True
    )

    fecha_actualizacion = models.DateTimeField(
        "última actualización",
        auto_now=True
    )

    # Define el orden y evita que una consulta tenga más de un diagnóstico principal.
    class Meta:
        verbose_name = "consulta médica"
        verbose_name_plural = "consultas médicas"
        ordering = ["-fecha_hora", "-id"]

    def __str__(self):
        return (
            f"{self.expediente.paciente.nombre_completo} - "
            f"{self.fecha_hora:%d/%m/%Y %H:%M}"
        )


# Guarda las mediciones físicas tomadas durante una consulta.
class SignosVitales(models.Model):

    # Permite registrar un solo conjunto de signos vitales por consulta.
    consulta = models.OneToOneField(
        Consulta,
        on_delete=models.PROTECT,
        related_name="signos_vitales",
        verbose_name="consulta"
    )

    peso_kg = models.DecimalField(
        "peso (kg)",
        max_digits=5,
        decimal_places=2,
        blank=True,
        null=True,
        validators=[MinValueValidator(0)]
    )

    estatura_cm = models.DecimalField(
        "estatura (cm)",
        max_digits=5,
        decimal_places=2,
        blank=True,
        null=True,
        validators=[MinValueValidator(0)]
    )

    temperatura_c = models.DecimalField(
        "temperatura (°C)",
        max_digits=4,
        decimal_places=1,
        blank=True,
        null=True,
        validators=[MinValueValidator(0)]
    )

    presion_sistolica = models.PositiveSmallIntegerField(
        "presión sistólica",
        blank=True,
        null=True
    )

    presion_diastolica = models.PositiveSmallIntegerField(
        "presión diastólica",
        blank=True,
        null=True
    )

    frecuencia_cardiaca = models.PositiveSmallIntegerField(
        "frecuencia cardiaca (lpm)",
        blank=True,
        null=True
    )

    frecuencia_respiratoria = models.PositiveSmallIntegerField(
        "frecuencia respiratoria (rpm)",
        blank=True,
        null=True
    )

    saturacion_oxigeno = models.DecimalField(
        "saturación de oxígeno (%)",
        max_digits=5,
        decimal_places=2,
        blank=True,
        null=True,
        validators=[
            MinValueValidator(0),
            MaxValueValidator(100)
        ]
    )

    observaciones = models.TextField(
        "observaciones",
        blank=True
    )

    class Meta:
        verbose_name = "signos vitales"
        verbose_name_plural = "signos vitales"

    def __str__(self):
        return (
            f"Signos vitales - "
            f"{self.consulta.expediente.paciente.nombre_completo}"
        )


# Guarda los diagnósticos asociados a una consulta.
class Diagnostico(models.Model):

    consulta = models.ForeignKey(
        Consulta,
        on_delete=models.PROTECT,
        related_name="diagnosticos",
        verbose_name="consulta"
    )

    descripcion = models.TextField(
        "diagnóstico"
    )

    principal = models.BooleanField(
        "diagnóstico principal",
        default=False
    )

    fecha_registro = models.DateTimeField(
        "fecha de registro",
        auto_now_add=True
    )

    class Meta:
        verbose_name = "diagnóstico"
        verbose_name_plural = "diagnósticos"
        ordering = ["-principal", "id"]

        constraints = [
            models.UniqueConstraint(
                fields=["consulta"],
                condition=Q(principal=True),
                name="un_diagnostico_principal_por_consulta"
            )
        ]

    def __str__(self):
        tipo = "Principal" if self.principal else "Secundario"
        return f"{tipo}: {self.descripcion}"


# Guarda los tratamientos e indicaciones asociados a una consulta.
class Tratamiento(models.Model):

    consulta = models.ForeignKey(
        Consulta,
        on_delete=models.PROTECT,
        related_name="tratamientos",
        verbose_name="consulta"
    )

    descripcion = models.TextField(
        "tratamiento"
    )

    indicaciones = models.TextField(
        "indicaciones",
        blank=True
    )

    fecha_registro = models.DateTimeField(
        "fecha de registro",
        auto_now_add=True
    )

    class Meta:
        verbose_name = "tratamiento"
        verbose_name_plural = "tratamientos"
        ordering = ["id"]

    def __str__(self):
        return self.descripcion