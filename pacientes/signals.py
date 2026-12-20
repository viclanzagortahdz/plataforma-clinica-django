# Crea automáticamente un expediente clínico cuando se registra un paciente.
from django.db.models.signals import post_save
from django.dispatch import receiver

from .models import Paciente, ExpedienteClinico

# Escucha cuándo se guarda un paciente y ejecuta la función siguiente.
@receiver(post_save, sender=Paciente)
# Crea el expediente automáticamente cuando el paciente es nuevo.
def crear_expediente_clinico(sender, instance, created, **kwargs):

    # Evita crear otro expediente cuando solamente se actualizan datos del paciente.
    if created:
        ExpedienteClinico.objects.get_or_create(
            paciente=instance
        )