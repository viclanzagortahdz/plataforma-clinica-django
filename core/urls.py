# Define la dirección de inicio que muestra el panel principal.
from django.urls import path

from . import views


# Conecta la página principal con la función que prepara el dashboard.
urlpatterns = [
    path("", views.dashboard, name="dashboard"),
]