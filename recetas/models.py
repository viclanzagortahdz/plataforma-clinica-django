# Define las recetas médicas y los medicamentos que contiene cada una.
from django.db import models
from django.utils import timezone

from consultas.models import Consulta


# Representa una receta médica relacionada con una consulta.
class Receta(models.Model):

    # Relaciona la receta con la consulta que la originó.
    consulta = models.ForeignKey(
        Consulta,
        on_delete=models.PROTECT,
        related_name="recetas",
        verbose_name="consulta médica"
    )

    folio = models.CharField(
        "folio",
        max_length=20,
        unique=True,
        blank=True,
        null=True,
        editable=False
    )

    fecha_emision = models.DateTimeField(
        "fecha de emisión",
        default=timezone.now
    )

    indicaciones_generales = models.TextField(
        "indicaciones generales",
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

    class Meta:
        verbose_name = "receta médica"
        verbose_name_plural = "recetas médicas"
        ordering = ["-fecha_emision", "-id"]

    # Guarda la receta y genera un folio cuando se registra por primera vez.
    def save(self, *args, **kwargs):
        es_nueva = self._state.adding

        super().save(*args, **kwargs)

        if es_nueva and not self.folio:
            folio = f"REC-{self.pk:06d}"

            type(self).objects.filter(
                pk=self.pk
            ).update(
                folio=folio
            )

            self.folio = folio

    def __str__(self):
        paciente = self.consulta.expediente.paciente

        return (
            f"{self.folio} - "
            f"{paciente.nombre_completo}"
        )


# Representa cada medicamento incluido en una receta.
class DetalleReceta(models.Model):

    # Relaciona cada medicamento con su receta.
    receta = models.ForeignKey(
        Receta,
        on_delete=models.PROTECT,
        related_name="detalles",
        verbose_name="receta"
    )

    medicamento = models.CharField(
        "medicamento",
        max_length=200
    )

    presentacion = models.CharField(
        "presentación",
        max_length=150,
        blank=True
    )

    dosis = models.CharField(
        "dosis",
        max_length=100
    )

    via_administracion = models.CharField(
        "vía de administración",
        max_length=100,
        blank=True
    )

    frecuencia = models.CharField(
        "frecuencia",
        max_length=100
    )

    duracion = models.CharField(
        "duración",
        max_length=100
    )

    indicaciones = models.TextField(
        "indicaciones",
        blank=True
    )

    class Meta:
        verbose_name = "detalle de receta"
        verbose_name_plural = "detalles de receta"
        ordering = ["id"]

    def __str__(self):
        return (
            f"{self.medicamento} - "
            f"{self.receta.folio}"
        )