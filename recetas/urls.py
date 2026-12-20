# Relaciona las direcciones de recetas con sus funciones.
from django.urls import path

from . import views


app_name = "recetas"


# Define las rutas para listar, crear, ver y generar el PDF de una receta.
urlpatterns = [

    path(
        "",
        views.lista_recetas,
        name="lista",
    ),

    path(
        "consulta/<int:consulta_pk>/nueva/",
        views.crear_receta,
        name="crear",
    ),

    path(
        "<int:pk>/",
        views.detalle_receta,
        name="detalle",
    ),

    path(
        "<int:pk>/pdf/",
        views.receta_pdf,
        name="pdf",
    ),
]