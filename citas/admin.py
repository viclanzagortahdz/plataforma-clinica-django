# Administra cómo se muestran las citas dentro del panel de administración de Django.
from django.contrib import admin

from .models import Cita


# Muestra la cita en el administrador con sus columnas, filtros y búsquedas.
@admin.register(Cita)
class CitaAdmin(admin.ModelAdmin):

    list_display = (
        "fecha",
        "hora",
        "paciente",
        "medico",
        "estado",
        "creado_por",
    )

    search_fields = (
        "paciente__numero_expediente",
        "paciente__nombres",
        "paciente__apellido_paterno",
        "paciente__apellido_materno",
        "medico__usuario__first_name",
        "medico__usuario__last_name",
        "motivo",
    )

    list_filter = (
        "estado",
        "fecha",
        "medico",
    )

    ordering = (
        "fecha",
        "hora",
    )

    readonly_fields = (
        "fecha_creacion",
        "fecha_actualizacion",
    )

    date_hierarchy = "fecha"