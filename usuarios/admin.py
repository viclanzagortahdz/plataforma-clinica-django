# Configura la administración de usuarios y perfiles médicos.
from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from .models import Usuario, PerfilMedico


# Permite administrar las cuentas y sus roles en el panel de Django.
@admin.register(Usuario)
class UsuarioAdmin(UserAdmin):
    # Agrega el campo de rol a la pantalla de edición del usuario.
    fieldsets = UserAdmin.fieldsets + (
        (
            "Información de la plataforma",
            {
                "fields": ("rol",),
            },
        ),
    )

    # Agrega correo y rol al formulario de creación de usuarios.
    add_fieldsets = UserAdmin.add_fieldsets + (
        (
            "Información de la plataforma",
            {
                "fields": ("email", "rol"),
            },
        ),
    )

    list_display = (
        "username",
        "first_name",
        "last_name",
        "email",
        "rol",
        "is_active",
        "is_staff",
    )

    list_filter = (
        "rol",
        "is_active",
        "is_staff",
    )

# Permite administrar los datos profesionales de cada médico.
@admin.register(PerfilMedico)
class PerfilMedicoAdmin(admin.ModelAdmin):
    list_display = (
        "usuario",
        "cedula_profesional",
        "especialidad",
        "telefono",
    )

    search_fields = (
        "usuario__username",
        "usuario__first_name",
        "usuario__last_name",
        "cedula_profesional",
    )