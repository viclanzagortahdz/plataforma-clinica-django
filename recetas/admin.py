# Configura la administración de recetas y sus medicamentos.
from django.contrib import admin

from .models import Receta, DetalleReceta


# Permite administrar los medicamentos dentro de una receta.
class DetalleRecetaInline(admin.TabularInline):
    model = DetalleReceta
    extra = 1
    min_num = 1
    validate_min = True


# Configura el listado y la búsqueda de recetas en el administrador.
@admin.register(Receta)
class RecetaAdmin(admin.ModelAdmin):

    list_display = (
        "folio",
        "paciente",
        "medico",
        "fecha_emision",
    )

    search_fields = (
        "folio",
        "consulta__expediente__paciente__numero_expediente",
        "consulta__expediente__paciente__nombres",
        "consulta__expediente__paciente__apellido_paterno",
        "consulta__medico__usuario__first_name",
        "consulta__medico__usuario__last_name",
    )

    list_filter = (
        "fecha_emision",
    )

    readonly_fields = (
        "folio",
        "fecha_creacion",
        "fecha_actualizacion",
    )

    date_hierarchy = "fecha_emision"

    inlines = [
        DetalleRecetaInline,
    ]

    @admin.display(description="Paciente")
    # Muestra el nombre del paciente relacionado con la receta.
    def paciente(self, obj):
        return obj.consulta.expediente.paciente.nombre_completo

    @admin.display(description="Médico")
    # Muestra el médico que realizó la consulta asociada.
    def medico(self, obj):
        return obj.consulta.medico


# Configura la administración de los medicamentos de cada receta.
@admin.register(DetalleReceta)
class DetalleRecetaAdmin(admin.ModelAdmin):

    list_display = (
        "receta",
        "medicamento",
        "dosis",
        "frecuencia",
        "duracion",
    )

    search_fields = (
        "medicamento",
        "receta__folio",
        "receta__consulta__expediente__paciente__numero_expediente",
        "receta__consulta__expediente__paciente__nombres",
    )