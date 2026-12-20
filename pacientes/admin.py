# Configura cómo se administran pacientes, expedientes y antecedentes clínicos.
from django.contrib import admin

from .models import (
    Paciente,
    ExpedienteClinico,
    AntecedenteClinico,
)

# Configura la lista y búsqueda de pacientes en el administrador.
@admin.register(Paciente)
class PacienteAdmin(admin.ModelAdmin):

    list_display = (
        "numero_expediente",
        "nombre_completo",
        "fecha_nacimiento",
        "sexo",
        "telefono",
        "activo",
        "fecha_registro",
    )

    search_fields = (
        "numero_expediente",
        "nombres",
        "apellido_paterno",
        "apellido_materno",
        "telefono",
        "correo",
    )

    list_filter = (
        "sexo",
        "activo",
        "fecha_registro",
    )

    readonly_fields = (
        "numero_expediente",
        "fecha_registro",
        "fecha_actualizacion",
    )


# Configura la administración de los expedientes clínicos.
@admin.register(ExpedienteClinico)
class ExpedienteClinicoAdmin(admin.ModelAdmin):

    list_display = (
        "paciente",
        "tipo_sanguineo",
        "fecha_creacion",
        "fecha_actualizacion",
    )

    search_fields = (
        "paciente__numero_expediente",
        "paciente__nombres",
        "paciente__apellido_paterno",
        "paciente__apellido_materno",
    )

    list_filter = (
        "tipo_sanguineo",
        "fecha_creacion",
    )

    readonly_fields = (
        "fecha_creacion",
        "fecha_actualizacion",
    )


# Configura la administración de los antecedentes clínicos.
@admin.register(AntecedenteClinico)
class AntecedenteClinicoAdmin(admin.ModelAdmin):

    list_display = (
        "expediente",
        "tipo",
        "descripcion",
        "activo",
        "fecha_registro",
    )

    search_fields = (
        "expediente__paciente__numero_expediente",
        "expediente__paciente__nombres",
        "expediente__paciente__apellido_paterno",
        "descripcion",
    )

    list_filter = (
        "tipo",
        "activo",
        "fecha_registro",
    )

    readonly_fields = (
        "fecha_registro",
        "fecha_actualizacion",
    )