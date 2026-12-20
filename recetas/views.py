# Contiene las funciones para listar, registrar, mostrar y generar recetas PDF.
from django.contrib import messages
from django.db import transaction
from django.db.models import Q
from django.http import HttpResponse
from django.shortcuts import (
    get_object_or_404,
    redirect,
    render,
)
from django.template.loader import render_to_string
from django.utils.dateparse import parse_date

from weasyprint import HTML

from configuracion.models import Consultorio
from consultas.models import Consulta
from usuarios.decorators import roles_permitidos
from usuarios.models import Usuario

from .forms import (
    RecetaForm,
    DetalleRecetaFormSet,
)
from .models import Receta


# Restringe el listado y la búsqueda de recetas al médico.
@roles_permitidos(
    Usuario.Rol.MEDICO
)
def lista_recetas(request):

    busqueda = request.GET.get(
        "q",
        ""
    ).strip()

    fecha_filtro = request.GET.get(
        "fecha",
        ""
    ).strip()

    # Prepara la consulta de recetas y carga sus datos relacionados.
    recetas = (
        Receta.objects
        .select_related(
            "consulta__expediente__paciente",
            "consulta__medico__usuario",
        )
        .prefetch_related(
            "detalles",
        )
        .all()
    )

    if busqueda:
        recetas = recetas.filter(
            Q(
                folio__icontains=busqueda
            )
            | Q(
                consulta__expediente__paciente__numero_expediente__icontains=busqueda
            )
            | Q(
                consulta__expediente__paciente__nombres__icontains=busqueda
            )
            | Q(
                consulta__expediente__paciente__apellido_paterno__icontains=busqueda
            )
            | Q(
                consulta__expediente__paciente__apellido_materno__icontains=busqueda
            )
            | Q(
                consulta__motivo_consulta__icontains=busqueda
            )
            | Q(
                consulta__medico__usuario__first_name__icontains=busqueda
            )
            | Q(
                consulta__medico__usuario__last_name__icontains=busqueda
            )
            | Q(
                detalles__medicamento__icontains=busqueda
            )
        ).distinct()

    fecha = parse_date(fecha_filtro) if fecha_filtro else None
    if fecha:
        recetas = recetas.filter(
            fecha_emision__date=fecha
        )
    else:
        fecha_filtro = ""

    contexto = {
        "recetas": recetas,
        "busqueda": busqueda,
        "fecha_filtro": fecha_filtro,
    }

    return render(
        request,
        "recetas/lista.html",
        contexto,
    )


# Permite al médico registrar una receta desde una consulta.
@roles_permitidos(
    Usuario.Rol.MEDICO
)
def crear_receta(
    request,
    consulta_pk,
):

    consulta = get_object_or_404(
        Consulta.objects.select_related(
            "expediente__paciente",
            "medico__usuario",
        ),
        pk=consulta_pk,
    )

    receta = Receta(
        consulta=consulta
    )

    if request.method == "POST":

        receta_form = RecetaForm(
            request.POST,
            instance=receta,
        )

        detalles_formset = (
            DetalleRecetaFormSet(
                request.POST,
                instance=receta,
                prefix="detalles",
            )
        )

        if (
            receta_form.is_valid()
            and detalles_formset.is_valid()
        ):

            # Guarda la receta y sus medicamentos como una sola operación.
            with transaction.atomic():

                receta = receta_form.save(
                    commit=False
                )

                receta.consulta = consulta
                receta.save()

                detalles_formset.instance = (
                    receta
                )

                detalles_formset.save()

            messages.success(
                request,
                (
                    "La receta médica fue "
                    "registrada correctamente."
                ),
            )

            return redirect(
                "recetas:detalle",
                pk=receta.pk,
            )

    else:

        receta_form = RecetaForm(
            instance=receta
        )

        detalles_formset = (
            DetalleRecetaFormSet(
                instance=receta,
                prefix="detalles",
            )
        )

    contexto = {
        "consulta": consulta,
        "paciente":
            consulta.expediente.paciente,
        "receta_form": receta_form,
        "detalles_formset":
            detalles_formset,
    }

    return render(
        request,
        "recetas/formulario.html",
        contexto,
    )


# Restringe al médico la consulta del detalle de una receta.
@roles_permitidos(
    Usuario.Rol.MEDICO
)
def detalle_receta(
    request,
    pk,
):

    receta = get_object_or_404(
        Receta.objects
        .select_related(
            "consulta__expediente__paciente",
            "consulta__medico__usuario",
        )
        .prefetch_related(
            "detalles"
        ),
        pk=pk,
    )

    contexto = {
        "receta": receta,
        "consulta": receta.consulta,
        "paciente":
            receta.consulta.expediente.paciente,
    }

    return render(
        request,
        "recetas/detalle.html",
        contexto,
    )


# Restringe al médico la generación y visualización del PDF.
@roles_permitidos(
    Usuario.Rol.MEDICO
)
def receta_pdf(
    request,
    pk,
):

    receta = get_object_or_404(
        Receta.objects
        .select_related(
            "consulta__expediente__paciente",
            "consulta__medico__usuario",
        )
        .prefetch_related(
            "detalles"
        ),
        pk=pk,
    )

    consultorio = (
        Consultorio.objects
        .filter(activo=True)
        .first()
    )

    contexto = {
        "receta": receta,
        "consulta": receta.consulta,
        "paciente":
            receta.consulta.expediente.paciente,
        "medico":
            receta.consulta.medico,
        "consultorio": consultorio,
    }

    # Convierte la plantilla HTML de la receta en texto listo para generar el PDF.
    html_string = render_to_string(
        "recetas/pdf.html",
        contexto,
    )

    # WeasyPrint convierte el contenido HTML en un archivo PDF.
    pdf = HTML(
        string=html_string,
        base_url=request.build_absolute_uri(
            "/"
        ),
    ).write_pdf()

    # Prepara la respuesta para que el navegador abra el PDF.
    response = HttpResponse(
        pdf,
        content_type="application/pdf",
    )

    response["Content-Disposition"] = (
        f'inline; filename="{receta.folio}.pdf"'
    )

    return response