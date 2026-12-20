# PLATAFORMA WEB DE SEGUIMIENTO Y CONTROL DE EXPEDIENTES CLÍNICOS PARA CONSULTORIOS MÉDICOS INDEPENDIENTES

Esta es una aplicación web que apoya a la generación de expedientes clínicos y llevar un control electrónico de estos.
Organiza el trabajo de recepción y la atención médica en un consultorio. Al registrar un paciente se crea su expediente. El médico puede consultar sus antecedentes, registrar una nueva consulta y generar una receta en PDF.

Este fue un proyecto de residencia profesional de un servidor con nombre **Victor Gabriel Lanzagorta Hernández**, de la carrera de Ingeniería en Sistemas Computacionales en el Instituto Tecnólogico Superior de Teziutlán.

El **alcance** llegó hasta un desarrollo local y pruebas manuales con datos ficticios. La configuración usa `DEBUG = True` y está destinada a demostraciones. No se incluyen expedientes, credenciales ni una base de datos poblada.

# Funciones por rol

Recepcionista:
- Registrar, buscar y editar pacientes
- Agendar citas y cambiar su estado

Médico:
- Registrar, buscar y editar pacientes
- Agendar citas y cambiar su estado
- Consultar expedientes y registrar antecedentes
- Registrar consultas, signos vitales, diagnósticos y tratamientos
- Crear recetas y exportarlas a PDF

El superusuario de Django se reserva para la administración. Para comprobar los permisos se utilizan cuentas ordinarias.

## Decisiones técnicas

La aplicación sigue el patrón  MTV (modelo, plantilla y vista) de Django. El ORM guarda la información en PostgreSQL mediante Psycopg. La interfaz combina plantillas HTML, Bootstrap y CSS.

- Para mantener únicamente un expediente por paciente, se usó una relación 1 a 1 y la instrucción [señal post_save](pacientes/signals.py) que crean un expediente de forma automatica al dar de alta al paciente.

- Para conservar el historial se relaciona cada [consulta](consultas/models.py) con el expediente mediante una clave foránea.

- Para evitar registros parciales, [registro de la consulta](consultas/views.py) agrupa las escrituras en una transacción atómica.

- Para restringir el acceso por URL a otras vistas, el [decorador de permisos](usuarios/decorators.py) comprueba la sesión y el rol en el servidor.

- El generador de recetas funciona con [WeasyPrint](recetas/views.py) y convierte una [plantilla HTML](templates/recetas/pdf.html) en PDF.

## Ejecución local en Windows

Se utiliza Python 3.13, Django 5.2, PostgreSQL y WeasyPrint 70. Las versiones de las dependencias de Python están en [requirements.txt](requirements.txt).

1. Instala Python 3.13 con el lanzador `py` y PostgreSQL. Prepara las bibliotecas de Pango según la [guía de WeasyPrint para Windows](https://doc.courtbouillon.org/weasyprint/stable/first_steps.html#windows). Django importa WeasyPrint al cargar las rutas de recetas.
2. Crea en PostgreSQL una base de datos vacía llamada `clinica_demo` y un usuario local del mismo nombre con contraseña propia. Asígnale la propiedad de esa base. Puedes elegir otros nombres si los ajustas en el paso 4.
3. Abre PowerShell en la carpeta que contiene `manage.py`. En una copia nueva, ejecuta estos comandos.

```powershell
py -3.13 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
Copy-Item .env.example .env
.\.venv\Scripts\python.exe -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
```

4. En `.env`, guarda la clave generada como valor de `DJANGO_SECRET_KEY` entre comillas simples. Completa `DB_PASSWORD` y verifica los demás datos de conexión. Mantén estos valores fuera de Git y de las capturas de pantalla.
5. Comprueba la configuración, aplica las migraciones, crea la cuenta de administración e inicia el servidor.

```powershell
.\.venv\Scripts\python.exe manage.py check
.\.venv\Scripts\python.exe manage.py migrate
.\.venv\Scripts\python.exe manage.py createsuperuser
.\.venv\Scripts\python.exe manage.py runserver
```

6. Entra en [Administración](http://127.0.0.1:8000/admin/). Registra un consultorio activo y dos cuentas ordinarias con correos ficticios distintos. Asigna a una el rol Médico y a la otra el rol Recepcionista. Crea un perfil médico vinculado a la primera con datos de demostración.
7. Cierra la sesión de administración. Entra en [Inicio de sesión](http://127.0.0.1:8000/login/) con cada cuenta. Para detener el servidor presiona Ctrl+C en la terminal.

## Recorrido de prueba manual

Usa exclusivamente información ficticia. Así sería el flujo en una instalación nueva.

Num. de Paso -> Acción -> Resultado esperado

1   -> En recepción, registrar un paciente de prueba y agendar una cita. -> El registro aparece en la lista de pacientes y la cita en la agenda.

2 -> Como médico, abrir el expediente de ese paciente y copiar su URL. -> Aparece el expediente creado al darlo de alta.

3 -> En otra sesión con rol Recepcionista, abrir la URL copiada. -> El servidor devuelve HTTP 403 y protege el contenido del expediente.

4 -> Como médico, registrar dos consultas para el paciente. -> Ambas consultas quedan asociadas al mismo expediente.

5 -> Generar una receta para una consulta y abrir el PDF. -> El documento muestra los datos ficticios y los medicamentos registrados.

## Estructura del proyecto

- [config](config/) y [core](core/) contienen la configuración de Django, las rutas generales y el panel principal.
- [usuarios](usuarios/) y [configuracion](configuracion/) gestionan las cuentas, los perfiles y los datos del consultorio.
- [pacientes](pacientes/), [citas](citas/), [consultas](consultas/) y [recetas](recetas/) implementan los flujos de atención.
- [templates](templates/) y [static](static/) contienen las pantallas y los estilos.
