# Configura la aplicación de pacientes y carga sus señales al iniciar Django.
from django.apps import AppConfig


# Define la aplicación y prepara la carga de sus señales.
class PacientesConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    name = "pacientes"

    # Importa las señales cuando Django termina de preparar esta aplicación.
    def ready(self):
        import pacientes.signals