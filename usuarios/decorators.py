# Contiene el control que limita cada vista según el rol del usuario.
from functools import wraps

from django.contrib.auth.decorators import login_required
from django.core.exceptions import PermissionDenied


# Crea un control reutilizable para limitar vistas según el rol permitido.
def roles_permitidos(*roles):
    def decorator(view_func):

        # Primero exige que la persona haya iniciado sesión antes de revisar su rol.
        @login_required
        @wraps(view_func)
        def wrapper(request, *args, **kwargs):

            # Permite continuar a una cuenta administradora de Django.
            if request.user.is_superuser:
                return view_func(request, *args, **kwargs)

            # Niega el acceso cuando el rol no está autorizado.
            if request.user.rol not in roles:
                raise PermissionDenied

            return view_func(request, *args, **kwargs)

        return wrapper

    return decorator