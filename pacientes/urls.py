# Relaciona las direcciones de pacientes y expedientes con sus funciones.
from django.urls import path

from . import views


app_name = "pacientes"


# Define las rutas para listar, crear, editar y consultar pacientes y expedientes.
urlpatterns = [

    path(
        "",
        views.lista_pacientes,
        name="lista",
    ),

    path(
        "nuevo/",
        views.crear_paciente,
        name="crear",
    ),

    path(
        "<int:pk>/",
        views.detalle_paciente,
        name="detalle",
    ),

    path(
        "<int:pk>/editar/",
        views.editar_paciente,
        name="editar",
    ),

    path(
    "<int:pk>/expediente/",
    views.detalle_expediente,
    name="expediente",
    ),

    path(
        "<int:pk>/expediente/editar/",
        views.editar_expediente,
        name="editar_expediente",
    ),

    path(
        "<int:pk>/expediente/antecedentes/nuevo/",
        views.crear_antecedente,
        name="crear_antecedente",
    ),

    path(
        "<int:pk>/expediente/antecedentes/<int:antecedente_pk>/editar/",
        views.editar_antecedente,
        name="editar_antecedente",
    ),

    path(
        "<int:pk>/expediente/antecedentes/<int:antecedente_pk>/estado/",
        views.cambiar_estado_antecedente,
        name="estado_antecedente",
    ),
]