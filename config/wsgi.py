# Prepara la aplicación para servidores que utilizan WSGI.
"""
WSGI config for config project.

It exposes the WSGI callable as a module-level variable named ``application``.

For more information on this file, see
https://docs.djangoproject.com/en/5.2/howto/deployment/wsgi/
"""

import os

from django.core.wsgi import get_wsgi_application

# Indica a Django dónde se encuentra la configuración del proyecto.
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')

# Prepara la aplicación para que un servidor compatible pueda ejecutarla.
application = get_wsgi_application()
