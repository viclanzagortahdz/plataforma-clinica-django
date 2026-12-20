# Relaciona las direcciones de citas con las funciones que las atienden.
from django.urls import path

from . import views


app_name = "citas"


# Lista las rutas para ver, crear, editar y cambiar el estado de una cita.
urlpatterns = [

    path(
        "",
        views.lista_citas,
        name="lista",
    ),

    path(
        "nueva/",
        views.crear_cita,
        name="crear",
    ),

    path(
        "<int:pk>/editar/",
        views.editar_cita,
        name="editar",
    ),

    path(
        "<int:pk>/estado/",
        views.cambiar_estado,
        name="cambiar_estado",
    ),
]