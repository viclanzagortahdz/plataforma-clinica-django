#!/usr/bin/env python
# Permite ejecutar comandos de Django desde la terminal.
"""Django's command-line utility for administrative tasks."""
import os
import sys


# Prepara y ejecuta los comandos de administración de Django.
def main():
    """Run administrative tasks."""
    # Indica qué archivo contiene la configuración del proyecto.
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
    try:
        # Carga la herramienta que interpreta los comandos escritos en la terminal.
        from django.core.management import execute_from_command_line
    except ImportError as exc:
        raise ImportError(
            "Couldn't import Django. Are you sure it's installed and "
            "available on your PYTHONPATH environment variable? Did you "
            "forget to activate a virtual environment?"
        ) from exc
    execute_from_command_line(sys.argv)


if __name__ == '__main__':
    main()
