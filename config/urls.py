# Define las direcciones principales y conecta las rutas de cada módulo.
from django.contrib import admin
from django.contrib.auth import views as auth_views
from django.urls import include, path


# Reúne las direcciones principales del sitio y conecta cada módulo con sus rutas.
urlpatterns = [
    # Abre el panel administrativo de Django.
    path("admin/", admin.site.urls),

    # Las siguientes rutas conectan el login, logout y los módulos principales.
    path(
        "login/",
        auth_views.LoginView.as_view(
            template_name="registration/login.html"
        ),
        name="login",
    ),

    path(
        "logout/",
        auth_views.LogoutView.as_view(),
        name="logout",
    ),

    path(
    "pacientes/",
    include("pacientes.urls")
    ),

    path(
    "citas/",
    include("citas.urls"),
    ),

    path(
    "consultas/",
    include("consultas.urls"),
    ),

    path(
    "recetas/",
    include("recetas.urls"),
    ),

    path("", include("core.urls")),

]