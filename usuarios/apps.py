# Define la configuración de la aplicación de usuarios.
from django.apps import AppConfig


# Define el nombre de la aplicación de usuarios.
class UsuariosConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'usuarios'
