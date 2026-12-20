# Define la configuración de la aplicación de citas.
from django.apps import AppConfig


# Define el nombre de la aplicación y el tipo de identificador de sus registros.
class CitasConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'citas'
