# Prepara la aplicación para servidores que utilizan ASGI.
"""
ASGI config for config project.

It exposes the ASGI callable as a module-level variable named ``application``.

For more information on this file, see
https://docs.djangoproject.com/en/5.2/howto/deployment/asgi/
"""

import os

from django.core.asgi import get_asgi_application

# Indica a Django dónde se encuentra la configuración del proyecto.
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')

# Prepara la aplicación para que un servidor compatible pueda ejecutarla.
application = get_asgi_application()
