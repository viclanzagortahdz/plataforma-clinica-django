# Configura la consulta, signos vitales, diagnósticos y tratamientos en el administrador.
#Aquí se configura la administración de modelos.

from django.contrib import admin

from .models import (
    Consulta,
    SignosVitales,
    Diagnostico,
    Tratamiento,
)


# Permite editar los signos vitales dentro de la pantalla de una consulta.
class SignosVitalesInline(admin.StackedInline):
    model = SignosVitales
    extra = 0
    max_num = 1


# Permite administrar diagnósticos desde la consulta.
class DiagnosticoInline(admin.TabularInline):
    model = Diagnostico
    extra = 1


# Permite administrar tratamientos desde la consulta.
class TratamientoInline(admin.TabularInline):
    model = Tratamiento
    extra = 1


# Configura el listado y los datos relacionados de las consultas.
@admin.register(Consulta)
class ConsultaAdmin(admin.ModelAdmin):

    list_display = (
        "id",
        "paciente",
        "medico",
        "fecha_hora",
        "motivo_consulta",
    )

    search_fields = (
        "expediente__paciente__numero_expediente",
        "expediente__paciente__nombres",
        "expediente__paciente__apellido_paterno",
        "expediente__paciente__apellido_materno",
        "motivo_consulta",
    )

    list_filter = (
        "fecha_hora",
        "medico",
    )

    readonly_fields = (
        "fecha_creacion",
        "fecha_actualizacion",
    )

    inlines = [
        SignosVitalesInline,
        DiagnosticoInline,
        TratamientoInline,
    ]

    @admin.display(description="Paciente")
    # Muestra el nombre del paciente relacionado con la consulta.
    def paciente(self, obj):
        return obj.expediente.paciente.nombre_completo


# Registra los signos vitales en el panel administrativo.
@admin.register(SignosVitales)
class SignosVitalesAdmin(admin.ModelAdmin):

    list_display = (
        "consulta",
        "peso_kg",
        "estatura_cm",
        "temperatura_c",
        "presion",
        "frecuencia_cardiaca",
        "saturacion_oxigeno",
    )

    @admin.display(description="Presión arterial")
    # Une los valores de presión sistólica y diastólica para mostrarlos juntos.
    def presion(self, obj):
        if (
            obj.presion_sistolica is not None
            and obj.presion_diastolica is not None
        ):
            return (
                f"{obj.presion_sistolica}/"
                f"{obj.presion_diastolica}"
            )

        return "-"


# Registra los diagnósticos en el panel administrativo.
@admin.register(Diagnostico)
class DiagnosticoAdmin(admin.ModelAdmin):

    list_display = (
        "consulta",
        "descripcion",
        "principal",
        "fecha_registro",
    )

    list_filter = (
        "principal",
        "fecha_registro",
    )

    search_fields = (
        "descripcion",
        "consulta__expediente__paciente__numero_expediente",
        "consulta__expediente__paciente__nombres",
    )


# Registra los tratamientos en el panel administrativo.
@admin.register(Tratamiento)
class TratamientoAdmin(admin.ModelAdmin):

    list_display = (
        "consulta",
        "descripcion",
        "fecha_registro",
    )

    search_fields = (
        "descripcion",
        "indicaciones",
        "consulta__expediente__paciente__numero_expediente",
    )