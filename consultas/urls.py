# Relaciona las direcciones de consultas con sus funciones.
#Aquí se definen las direcciones del modulo

from django.urls import path

from . import views


app_name = "consultas"


# Define las rutas para listar consultas, registrar una y ver su detalle.
urlpatterns = [

    path(
        "",
        views.lista_consultas,
        name="lista",
    ),

    path(
        "paciente/<int:paciente_pk>/nueva/",
        views.crear_consulta,
        name="crear",
    ),

    path(
        "<int:pk>/",
        views.detalle_consulta,
        name="detalle",
    ),
]