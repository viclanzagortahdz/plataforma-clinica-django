# Define la configuración de la aplicación de consultorio.
from django.apps import AppConfig


# Define el nombre de la aplicación de configuración.
class ConfiguracionConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'configuracion'
