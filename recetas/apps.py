# Define la configuración de la aplicación de recetas.
from django.apps import AppConfig


# Define el nombre de la aplicación de recetas.
class RecetasConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'recetas'
