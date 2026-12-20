# Contiene la lógica para consultar y registrar la información médica.
#Aquí se define la lógica del funcionamiento

from django.contrib import messages
from django.db import transaction
from django.db.models import Q
from django.utils.dateparse import parse_date
from django.shortcuts import (
    get_object_or_404,
    redirect,
    render,
)

from pacientes.models import Paciente
from usuarios.decorators import roles_permitidos
from usuarios.models import (
    Usuario,
    PerfilMedico,
)

from .forms import (
    ConsultaForm,
    SignosVitalesForm,
    DiagnosticoFormSet,
    TratamientoFormSet,
)

from .models import (
    Consulta,
    SignosVitales,
)


# Protege el listado de consultas y permite buscar por paciente, médico, motivo o fecha.
@roles_permitidos(
    Usuario.Rol.MEDICO
)
def lista_consultas(request):

    busqueda = request.GET.get(
        "q",
        ""
    ).strip()

    fecha_filtro = request.GET.get(
        "fecha",
        ""
    ).strip()

    # Prepara la consulta de datos y carga relaciones para evitar búsquedas repetidas.
    consultas = (
        Consulta.objects
        .select_related(
            "expediente__paciente",
            "medico__usuario",
        )
        .prefetch_related(
            "diagnosticos",
        )
        .all()
    )

    if busqueda:
        consultas = consultas.filter(
            Q(
                expediente__paciente__numero_expediente__icontains=busqueda
            )
            | Q(
                expediente__paciente__nombres__icontains=busqueda
            )
            | Q(
                expediente__paciente__apellido_paterno__icontains=busqueda
            )
            | Q(
                expediente__paciente__apellido_materno__icontains=busqueda
            )
            | Q(
                motivo_consulta__icontains=busqueda
            )
            | Q(
                sintomas__icontains=busqueda
            )
            | Q(
                medico__usuario__first_name__icontains=busqueda
            )
            | Q(
                medico__usuario__last_name__icontains=busqueda
            )
        )

    fecha = parse_date(fecha_filtro) if fecha_filtro else None
    if fecha:
        consultas = consultas.filter(
            fecha_hora__date=fecha
        )
    else:
        fecha_filtro = ""

    contexto = {
        "consultas": consultas,
        "busqueda": busqueda,
        "fecha_filtro": fecha_filtro,
    }

    return render(
        request,
        "consultas/lista.html",
        contexto,
    )


# Restringe al médico el registro de consultas y sus datos relacionados.
@roles_permitidos(
    Usuario.Rol.MEDICO
)
def crear_consulta(
    request,
    paciente_pk,
):

    paciente = get_object_or_404(
        Paciente,
        pk=paciente_pk,
    )

    expediente = paciente.expediente

    perfil_medico = get_object_or_404(
        PerfilMedico,
        usuario=request.user,
    )

    consulta = Consulta(
        expediente=expediente,
        medico=perfil_medico,
    )

    if request.method == "POST":

        consulta_form = ConsultaForm(
            request.POST,
            instance=consulta,
        )

        signos_form = SignosVitalesForm(
            request.POST,
        )

        diagnosticos_formset = (
            DiagnosticoFormSet(
                request.POST,
                instance=consulta,
                prefix="diagnosticos",
            )
        )

        tratamientos_formset = (
            TratamientoFormSet(
                request.POST,
                instance=consulta,
                prefix="tratamientos",
            )
        )

        # Solo guarda la información cuando todos los formularios son válidos.
        if (
            consulta_form.is_valid()
            and signos_form.is_valid()
            and diagnosticos_formset.is_valid()
            and tratamientos_formset.is_valid()
        ):

            # Agrupa los guardados: si ocurre un error, se evita dejar la consulta incompleta.
            with transaction.atomic():

                # Prepara la consulta para asignarle el expediente y el médico correctos.
                consulta = (
                    consulta_form.save(
                        commit=False
                    )
                )

                consulta.expediente = (
                    expediente
                )

                consulta.medico = (
                    perfil_medico
                )

                consulta.save()

                # Guarda los signos vitales únicamente si el formulario fue modificado.
                if signos_form.has_changed():

                    signos = signos_form.save(
                        commit=False
                    )

                    signos.consulta = consulta
                    signos.save()

                # Relaciona los diagnósticos capturados con la consulta recién guardada.
                diagnosticos_formset.instance = (
                    consulta
                )

                diagnosticos_formset.save()

                # Relaciona los tratamientos capturados con la consulta recién guardada.
                tratamientos_formset.instance = (
                    consulta
                )

                tratamientos_formset.save()

            messages.success(
                request,
                "La consulta médica fue "
                "registrada correctamente."
            )

            return redirect(
                "consultas:detalle",
                pk=consulta.pk,
            )

    else:

        consulta_form = ConsultaForm(
            instance=consulta
        )

        signos_form = SignosVitalesForm()

        diagnosticos_formset = (
            DiagnosticoFormSet(
                instance=consulta,
                prefix="diagnosticos",
            )
        )

        tratamientos_formset = (
            TratamientoFormSet(
                instance=consulta,
                prefix="tratamientos",
            )
        )

    contexto = {
        "paciente": paciente,
        "expediente": expediente,
        "consulta_form": consulta_form,
        "signos_form": signos_form,
        "diagnosticos_formset":
            diagnosticos_formset,
        "tratamientos_formset":
            tratamientos_formset,
    }

    return render(
        request,
        "consultas/formulario.html",
        contexto,
    )


# Restringe al médico la consulta del detalle clínico.
@roles_permitidos(
    Usuario.Rol.MEDICO
)
def detalle_consulta(
    request,
    pk,
):

    consulta = get_object_or_404(
        Consulta.objects
        .select_related(
            "expediente__paciente",
            "medico__usuario",
        )
        .prefetch_related(
            "diagnosticos",
            "tratamientos",
            "recetas__detalles",
        ),
        pk=pk,
    )

    try:
        signos = consulta.signos_vitales

    except SignosVitales.DoesNotExist:
        signos = None

    contexto = {
        "consulta": consulta,
        "paciente":
            consulta.expediente.paciente,
        "signos": signos,
    }

    return render(
        request,
        "consultas/detalle.html",
        contexto,
    )