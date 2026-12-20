# Define la configuración de la aplicación de consultas.
from django.apps import AppConfig


# Define el nombre de la aplicación de consultas.
class ConsultasConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'consultas'
