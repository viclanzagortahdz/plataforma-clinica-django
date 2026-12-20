# Contiene las funciones que muestran, registran, editan y actualizan las citas.
from django.contrib import messages
from django.db.models import Q
from django.shortcuts import (
    get_object_or_404,
    redirect,
    render,
)

from usuarios.decorators import roles_permitidos
from usuarios.models import Usuario

from .forms import CitaForm
from .models import Cita


# Permite que médico y recepcionista utilicen las funciones de citas.
ROLES_CITAS = (
    Usuario.Rol.MEDICO,
    Usuario.Rol.RECEPCIONISTA,
)


# Protege el listado de citas y permite buscar por texto, fecha o estado.
@roles_permitidos(*ROLES_CITAS)
def lista_citas(request):

    busqueda = request.GET.get(
        "q",
        ""
    ).strip()

    fecha = request.GET.get(
        "fecha",
        ""
    ).strip()

    estado = request.GET.get(
        "estado",
        ""
    ).strip()

    # Prepara la consulta de citas y trae de una vez datos relacionados.
    citas = (
        Cita.objects
        .select_related(
            "paciente",
            "medico__usuario",
            "creado_por",
        )
        .all()
    )

    # Aplica el filtro de texto cuando se escribió algo en el buscador.
    if busqueda:

        citas = citas.filter(
            Q(
                paciente__numero_expediente__icontains=
                busqueda
            )
            | Q(
                paciente__nombres__icontains=
                busqueda
            )
            | Q(
                paciente__apellido_paterno__icontains=
                busqueda
            )
            | Q(
                paciente__apellido_materno__icontains=
                busqueda
            )
            | Q(
                motivo__icontains=busqueda
            )
        )

    if fecha:

        citas = citas.filter(
            fecha=fecha
        )

    if estado:

        citas = citas.filter(
            estado=estado
        )

    citas = citas.order_by(
        "fecha",
        "hora",
    )

    # Reúne los datos que necesita la plantilla para mostrar las citas.
    contexto = {
        "citas": citas,
        "busqueda": busqueda,
        "fecha_filtro": fecha,
        "estado_filtro": estado,
        "estados": Cita.Estado.choices,
    }

    return render(
        request,
        "citas/lista.html",
        contexto,
    )


# Permite registrar citas a los usuarios con rol de médico o recepcionista.
@roles_permitidos(*ROLES_CITAS)
def crear_cita(request):

    if request.method == "POST":

        form = CitaForm(
            request.POST
        )

        if form.is_valid():

            # Crea el objeto sin guardarlo todavía para asignarle quién lo registró.
            cita = form.save(
                commit=False
            )

            # Guarda como creador al usuario que inició sesión.
            cita.creado_por = (
                request.user
            )

            cita.save()

            messages.success(
                request,
                "La cita fue registrada "
                "correctamente."
            )

            return redirect(
                "citas:lista"
            )

    else:

        form = CitaForm()

    return render(
        request,
        "citas/formulario.html",
        {
            "form": form,
            "titulo": "Registrar cita",
        },
    )


# Permite editar una cita a los usuarios con rol autorizado.
@roles_permitidos(*ROLES_CITAS)
def editar_cita(request, pk):

    cita = get_object_or_404(
        Cita,
        pk=pk,
    )

    if request.method == "POST":

        form = CitaForm(
            request.POST,
            instance=cita,
        )

        if form.is_valid():

            form.save()

            messages.success(
                request,
                "La cita fue actualizada "
                "correctamente."
            )

            return redirect(
                "citas:lista"
            )

    else:

        form = CitaForm(
            instance=cita
        )

    return render(
        request,
        "citas/formulario.html",
        {
            "form": form,
            "titulo": "Editar cita",
            "cita": cita,
        },
    )


# Protege el cambio de estado de una cita según el rol del usuario.
@roles_permitidos(*ROLES_CITAS)
def cambiar_estado(request, pk):

    cita = get_object_or_404(
        Cita,
        pk=pk,
    )

    # Evita que el cambio de estado se realice mediante una solicitud de consulta.
    if request.method != "POST":

        return redirect(
            "citas:lista"
        )

    nuevo_estado = request.POST.get(
        "estado"
    )

    # Obtiene los estados permitidos para comprobar el valor recibido.
    estados_validos = [
        valor
        for valor, etiqueta
        in Cita.Estado.choices
    ]

    # Rechaza valores que no pertenecen a los estados definidos.
    if nuevo_estado not in estados_validos:

        messages.error(
            request,
            "El estado seleccionado "
            "no es válido."
        )

        return redirect(
            "citas:lista"
        )

    # Comprueba que el horario siga libre antes de reactivar una cita.
    # Si se intenta reactivar una cita
    # cancelada, comprobamos que el horario
    # siga disponible.
    if nuevo_estado != Cita.Estado.CANCELADA:

        conflicto = (
            Cita.objects
            .filter(
                medico=cita.medico,
                fecha=cita.fecha,
                hora=cita.hora,
            )
            .exclude(
                pk=cita.pk
            )
            .exclude(
                estado=Cita.Estado.CANCELADA
            )
            .exists()
        )

        if conflicto:

            messages.error(
                request,
                "No es posible cambiar "
                "el estado porque el médico "
                "ya tiene otra cita activa "
                "en ese horario."
            )

            return redirect(
                "citas:lista"
            )

    # Asigna el nuevo estado a la cita.
    cita.estado = nuevo_estado

    cita.save(
        update_fields=[
            "estado",
            "fecha_actualizacion",
        ]
    )

    messages.success(
        request,
        "El estado de la cita "
        "fue actualizado."
    )

    return redirect(
        "citas:lista"
    )