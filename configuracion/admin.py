# Configura cómo se administra la información del consultorio.
from django.contrib import admin

from .models import Consultorio


# Permite administrar los datos del consultorio desde el panel de Django.
@admin.register(Consultorio)
class ConsultorioAdmin(admin.ModelAdmin):

    # Define las columnas que se muestran en el listado.
    list_display = (
        "nombre",
        "telefono",
        "correo",
        "activo",
        "fecha_actualizacion",
    )

    # Permite buscar consultorios por sus datos principales.
    search_fields = (
        "nombre",
        "direccion",
        "telefono",
        "correo",
    )

    list_filter = (
        "activo",
    )

    readonly_fields = (
        "fecha_creacion",
        "fecha_actualizacion",
    )