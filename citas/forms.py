# Define el formulario para registrar y validar citas.
from django import forms

from pacientes.models import Paciente
from usuarios.models import PerfilMedico

from .models import Cita


# Formulario conectado al modelo Cita.
class CitaForm(forms.ModelForm):

    # Indica qué campos se muestran y cómo se ven los controles.
    class Meta:
        model = Cita

        fields = [
            "paciente",
            "medico",
            "fecha",
            "hora",
            "motivo",
            "estado",
            "observaciones",
        ]

        widgets = {
            "fecha": forms.DateInput(
                attrs={"type": "date"},
                format="%Y-%m-%d",
            ),
            "hora": forms.TimeInput(
                attrs={"type": "time"},
                format="%H:%M",
            ),
            "observaciones": forms.Textarea(
                attrs={"rows": 3}
            ),
        }

    # Ajusta las opciones de pacientes y médicos que aparecen en el formulario.
    def __init__(self, *args, **kwargs):

        super().__init__(*args, **kwargs)

        self.fields["fecha"].input_formats = [
            "%Y-%m-%d"
        ]

        self.fields["hora"].input_formats = [
            "%H:%M",
            "%H:%M:%S",
        ]

        # Solo ofrece pacientes activos para seleccionar.
        self.fields["paciente"].queryset = (
            Paciente.objects
            .filter(activo=True)
            .order_by(
                "apellido_paterno",
                "apellido_materno",
                "nombres",
            )
        )

        # Solo ofrece médicos con cuenta activa y rol de médico.
        self.fields["medico"].queryset = (
            PerfilMedico.objects
            .filter(
                usuario__is_active=True,
                usuario__rol="MEDICO",
            )
            .select_related("usuario")
            .order_by(
                "usuario__first_name",
                "usuario__last_name",
            )
        )

        # Aplica clases visuales a los campos del formulario.
        for field in self.fields.values():

            if isinstance(
                field.widget,
                forms.CheckboxInput
            ):
                field.widget.attrs["class"] = (
                    "form-check-input"
                )

            else:
                field.widget.attrs["class"] = (
                    "form-control"
                )

    # Comprueba que el médico no tenga otra cita activa en la misma fecha y hora.
    def clean(self):

        cleaned_data = super().clean()

        medico = cleaned_data.get("medico")
        fecha = cleaned_data.get("fecha")
        hora = cleaned_data.get("hora")
        estado = cleaned_data.get("estado")

        if (
            medico
            and fecha
            and hora
            and estado != Cita.Estado.CANCELADA
        ):

            citas_existentes = Cita.objects.filter(
                medico=medico,
                fecha=fecha,
                hora=hora,
            ).exclude(
                estado=Cita.Estado.CANCELADA
            )

            if self.instance.pk:
                citas_existentes = (
                    citas_existentes.exclude(
                        pk=self.instance.pk
                    )
                )

            if citas_existentes.exists():

                raise forms.ValidationError(
                    "El médico ya tiene una cita "
                    "registrada en esa fecha y hora."
                )

        return cleaned_data