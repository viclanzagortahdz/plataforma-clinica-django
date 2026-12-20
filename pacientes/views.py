# Contiene las funciones para registrar, consultar y actualizar pacientes y expedientes.
from django.contrib import messages
from django.db.models import Q
from django.shortcuts import (
    get_object_or_404,
    redirect,
    render,
)

from usuarios.decorators import roles_permitidos
from usuarios.models import Usuario

from .forms import (
    PacienteForm,
    ExpedienteClinicoForm,
    AntecedenteClinicoForm,
)

from .models import (
    Paciente,
    ExpedienteClinico,
    AntecedenteClinico,
)


# Permite que médico y recepcionista utilicen las funciones generales de pacientes.
ROLES_PACIENTES = (
    Usuario.Rol.MEDICO,
    Usuario.Rol.RECEPCIONISTA,
)


# Protege el listado de pacientes para los dos roles autorizados.
@roles_permitidos(*ROLES_PACIENTES)
def lista_pacientes(request):

    busqueda = request.GET.get("q", "").strip()

    pacientes = Paciente.objects.all()

    if busqueda:
        pacientes = pacientes.filter(
            Q(numero_expediente__icontains=busqueda)
            | Q(nombres__icontains=busqueda)
            | Q(apellido_paterno__icontains=busqueda)
            | Q(apellido_materno__icontains=busqueda)
            | Q(telefono__icontains=busqueda)
        )

    contexto = {
        "pacientes": pacientes,
        "busqueda": busqueda,
    }

    return render(
        request,
        "pacientes/lista.html",
        contexto,
    )


# Permite registrar pacientes a médicos y recepcionistas.
@roles_permitidos(*ROLES_PACIENTES)
def crear_paciente(request):

    if request.method == "POST":

        form = PacienteForm(request.POST)

        if form.is_valid():

            paciente = form.save()

            messages.success(
                request,
                (
                    "Paciente registrado correctamente. "
                    f"Expediente: {paciente.numero_expediente}"
                ),
            )

            return redirect(
                "pacientes:detalle",
                pk=paciente.pk,
            )

    else:
        form = PacienteForm()

    return render(
        request,
        "pacientes/formulario.html",
        {
            "form": form,
            "titulo": "Registrar paciente",
        },
    )


# Permite consultar los datos generales del paciente a los dos roles.
@roles_permitidos(*ROLES_PACIENTES)
def detalle_paciente(request, pk):

    paciente = get_object_or_404(
        Paciente,
        pk=pk,
    )

    return render(
        request,
        "pacientes/detalle.html",
        {
            "paciente": paciente,
        },
    )


# Permite editar los datos generales del paciente a los dos roles.
@roles_permitidos(*ROLES_PACIENTES)
def editar_paciente(request, pk):

    paciente = get_object_or_404(
        Paciente,
        pk=pk,
    )

    if request.method == "POST":

        form = PacienteForm(
            request.POST,
            instance=paciente,
        )

        if form.is_valid():

            form.save()

            messages.success(
                request,
                "Los datos del paciente fueron actualizados.",
            )

            return redirect(
                "pacientes:detalle",
                pk=paciente.pk,
            )

    else:

        form = PacienteForm(
            instance=paciente
        )

    return render(
        request,
        "pacientes/formulario.html",
        {
            "form": form,
            "titulo": "Editar paciente",
            "paciente": paciente,
        },
    )

# Restringe al médico la consulta del expediente clínico.
@roles_permitidos(
    Usuario.Rol.MEDICO
)
def detalle_expediente(request, pk):

    paciente = get_object_or_404(
        Paciente,
        pk=pk,
    )

    # Obtiene el expediente existente o lo crea si todavía no existe.
    expediente, creado = (
        ExpedienteClinico.objects.get_or_create(
            paciente=paciente
        )
    )

    antecedentes = (
        expediente.antecedentes
        .all()
        .order_by(
            "-activo",
            "tipo",
            "-fecha_registro",
        )
    )

    consultas = (
        expediente.consultas
        .select_related(
            "medico__usuario"
        )
        .prefetch_related(
            "diagnosticos",
            "tratamientos",
        )
        .all()
    )

    contexto = {
        "paciente": paciente,
        "expediente": expediente,
        "antecedentes": antecedentes,
        "consultas": consultas,
    }

    return render(
        request,
        "pacientes/expediente.html",
        contexto,
    )

# Restringe al médico la edición del expediente clínico.
@roles_permitidos(
    Usuario.Rol.MEDICO
)
def editar_expediente(request, pk):

    paciente = get_object_or_404(
        Paciente,
        pk=pk,
    )

    expediente, creado = (
        ExpedienteClinico.objects.get_or_create(
            paciente=paciente
        )
    )

    if request.method == "POST":

        form = ExpedienteClinicoForm(
            request.POST,
            instance=expediente,
        )

        if form.is_valid():

            form.save()

            messages.success(
                request,
                "El expediente clínico fue actualizado correctamente."
            )

            return redirect(
                "pacientes:expediente",
                pk=paciente.pk,
            )

    else:

        form = ExpedienteClinicoForm(
            instance=expediente
        )

    return render(
        request,
        "pacientes/expediente_formulario.html",
        {
            "form": form,
            "paciente": paciente,
        },
    )

# Restringe al médico el registro de antecedentes clínicos.
@roles_permitidos(
    Usuario.Rol.MEDICO
)
def crear_antecedente(request, pk):

    paciente = get_object_or_404(
        Paciente,
        pk=pk,
    )

    expediente, creado = (
        ExpedienteClinico.objects.get_or_create(
            paciente=paciente
        )
    )

    if request.method == "POST":

        form = AntecedenteClinicoForm(
            request.POST
        )

        if form.is_valid():

            antecedente = form.save(
                commit=False
            )

            antecedente.expediente = expediente

            antecedente.save()

            messages.success(
                request,
                "El antecedente clínico fue registrado correctamente."
            )

            return redirect(
                "pacientes:expediente",
                pk=paciente.pk,
            )

    else:

        form = AntecedenteClinicoForm()

    return render(
        request,
        "pacientes/antecedente_formulario.html",
        {
            "form": form,
            "paciente": paciente,
            "titulo": "Registrar antecedente clínico",
        },
    )

# Restringe al médico la edición de antecedentes clínicos.
@roles_permitidos(
    Usuario.Rol.MEDICO
)
def editar_antecedente(
    request,
    pk,
    antecedente_pk,
):

    paciente = get_object_or_404(
        Paciente,
        pk=pk,
    )

    antecedente = get_object_or_404(
        AntecedenteClinico,
        pk=antecedente_pk,
        expediente__paciente=paciente,
    )

    if request.method == "POST":

        form = AntecedenteClinicoForm(
            request.POST,
            instance=antecedente,
        )

        if form.is_valid():

            form.save()

            messages.success(
                request,
                "El antecedente clínico fue actualizado."
            )

            return redirect(
                "pacientes:expediente",
                pk=paciente.pk,
            )

    else:

        form = AntecedenteClinicoForm(
            instance=antecedente
        )

    return render(
        request,
        "pacientes/antecedente_formulario.html",
        {
            "form": form,
            "paciente": paciente,
            "titulo": "Editar antecedente clínico",
        },
    )

# Restringe al médico la activación o desactivación de antecedentes.
@roles_permitidos(
    Usuario.Rol.MEDICO
)
def cambiar_estado_antecedente(
    request,
    pk,
    antecedente_pk,
):

    if request.method != "POST":

        return redirect(
            "pacientes:expediente",
            pk=pk,
        )

    paciente = get_object_or_404(
        Paciente,
        pk=pk,
    )

    antecedente = get_object_or_404(
        AntecedenteClinico,
        pk=antecedente_pk,
        expediente__paciente=paciente,
    )

    antecedente.activo = (
        not antecedente.activo
    )

    antecedente.save(
        update_fields=[
            "activo",
            "fecha_actualizacion",
        ]
    )

    messages.success(
        request,
        "El estado del antecedente fue actualizado."
    )

    return redirect(
        "pacientes:expediente",
        pk=paciente.pk,
    )

    