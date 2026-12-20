# Define la configuración de la aplicación principal.
from django.apps import AppConfig


# Define la aplicación que contiene el panel principal.
class CoreConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'core'
