# Prepara los datos que se muestran en el panel principal según el usuario.
from django.contrib.auth.decorators import login_required
from django.db.models import Q
from django.shortcuts import render
from django.utils import timezone

from citas.models import Cita
from consultas.models import Consulta
from pacientes.models import Paciente
from usuarios.models import (
    Usuario,
    PerfilMedico,
)


# Exige que el usuario haya iniciado sesión para abrir el panel principal.
@login_required
# Prepara los indicadores y las listas que aparecen en el panel de inicio.
def dashboard(request):

    # Obtiene la fecha y hora local que usa el panel.
    ahora = timezone.localtime()

    hoy = ahora.date()

    hora_actual = (
        ahora.time()
        .replace(tzinfo=None)
    )

    # -------------------------------------------------
    # PACIENTES
    # -------------------------------------------------

    # Cuenta los pacientes que se encuentran activos.
    total_pacientes = (
        Paciente.objects
        .filter(activo=True)
        .count()
    )

    # -------------------------------------------------
    # CITAS
    # -------------------------------------------------

    # Prepara la consulta de citas y carga los datos relacionados.
    citas_base = (
        Cita.objects
        .select_related(
            "paciente",
            "medico__usuario",
            "creado_por",
        )
    )

    perfil_medico = None

    # Si el usuario es médico,
    # mostramos solamente sus citas.
    # Si entra el médico, limita las citas a su propio perfil.
    if request.user.rol == Usuario.Rol.MEDICO:

        try:
            perfil_medico = (
                request.user.perfil_medico
            )

        except PerfilMedico.DoesNotExist:
            perfil_medico = None

        if perfil_medico:

            citas_base = (
                citas_base.filter(
                    medico=perfil_medico
                )
            )

        else:

            citas_base = (
                citas_base.none()
            )

    # Recepcionista:
    # puede ver las citas generales.

    # Obtiene las citas correspondientes al día actual.
    citas_hoy = (
        citas_base
        .filter(
            fecha=hoy
        )
        .order_by(
            "hora"
        )
    )

    total_citas_hoy = (
        citas_hoy.count()
    )

    citas_programadas_hoy = (
        citas_hoy
        .filter(
            estado=Cita.Estado.PROGRAMADA
        )
        .count()
    )

    # -------------------------------------------------
    # PRÓXIMAS CITAS
    # -------------------------------------------------

    # Busca las próximas citas programadas y muestra solo las primeras cinco.
    proximas_citas = (
        citas_base
        .filter(
            Q(fecha__gt=hoy)
            |
            Q(
                fecha=hoy,
                hora__gte=hora_actual,
            ),
            estado=Cita.Estado.PROGRAMADA,
        )
        .order_by(
            "fecha",
            "hora",
        )[:5]
    )

    # -------------------------------------------------
    # CONSULTAS
    # Solo deben mostrarse al médico.
    # -------------------------------------------------

    # Inicializa la lista de consultas recientes para mostrarla solo al médico.
    consultas_recientes = []

    total_consultas_hoy = 0

    # Carga las consultas del médico únicamente cuando el usuario tiene ese rol.
    if (
        request.user.rol
        == Usuario.Rol.MEDICO
        and perfil_medico
    ):

        consultas_medico = (
            Consulta.objects
            .filter(
                medico=perfil_medico
            )
            .select_related(
                "expediente__paciente",
                "medico__usuario",
            )
        )

        total_consultas_hoy = (
            consultas_medico
            .filter(
                fecha_hora__date=hoy
            )
            .count()
        )

        consultas_recientes = (
            consultas_medico
            .order_by(
                "-fecha_hora"
            )[:5]
        )

    # Agrupa los indicadores y listas que utilizará la plantilla del panel.
    contexto = {
        "hoy": hoy,

        "total_pacientes":
            total_pacientes,

        "total_citas_hoy":
            total_citas_hoy,

        "citas_programadas_hoy":
            citas_programadas_hoy,

        "proximas_citas":
            proximas_citas,

        "total_consultas_hoy":
            total_consultas_hoy,

        "consultas_recientes":
            consultas_recientes,
    }

    return render(
        request,
        "core/dashboard.html",
        contexto,
    )