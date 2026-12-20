# Define los formularios para capturar una consulta y sus datos relacionados.
#Aquí se definen y validan formularios

from django import forms
from django.forms import (
    BaseInlineFormSet,
    inlineformset_factory,
)

from .models import (
    Consulta,
    SignosVitales,
    Diagnostico,
    Tratamiento,
)


# Formulario para capturar los datos principales de una consulta.
class ConsultaForm(forms.ModelForm):

    class Meta:
        model = Consulta

        fields = [
            "fecha_hora",
            "motivo_consulta",
            "sintomas",
            "exploracion_fisica",
            "observaciones",
        ]

        widgets = {
            "fecha_hora": forms.DateTimeInput(
                attrs={
                    "type": "datetime-local",
                    "class": "form-control",
                },
                format="%Y-%m-%dT%H:%M",
            ),
            "motivo_consulta": forms.Textarea(
                attrs={
                    "class": "form-control",
                    "rows": 3,
                }
            ),
            "sintomas": forms.Textarea(
                attrs={
                    "class": "form-control",
                    "rows": 3,
                }
            ),
            "exploracion_fisica": forms.Textarea(
                attrs={
                    "class": "form-control",
                    "rows": 4,
                }
            ),
            "observaciones": forms.Textarea(
                attrs={
                    "class": "form-control",
                    "rows": 3,
                }
            ),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields["fecha_hora"].input_formats = [
            "%Y-%m-%dT%H:%M",
        ]


# Formulario para registrar los signos vitales del paciente.
class SignosVitalesForm(forms.ModelForm):

    class Meta:
        model = SignosVitales

        fields = [
            "peso_kg",
            "estatura_cm",
            "temperatura_c",
            "presion_sistolica",
            "presion_diastolica",
            "frecuencia_cardiaca",
            "frecuencia_respiratoria",
            "saturacion_oxigeno",
            "observaciones",
        ]

        widgets = {
            "observaciones": forms.Textarea(
                attrs={"rows": 2}
            ),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        for field in self.fields.values():
            field.widget.attrs["class"] = "form-control"


# Formulario para capturar un diagnóstico.
class DiagnosticoForm(forms.ModelForm):

    class Meta:
        model = Diagnostico

        fields = [
            "descripcion",
            "principal",
        ]

        widgets = {
            "descripcion": forms.Textarea(
                attrs={
                    "class": "form-control",
                    "rows": 2,
                }
            ),
            "principal": forms.CheckboxInput(
                attrs={
                    "class": "form-check-input"
                }
            ),
        }


# Formulario para capturar un tratamiento e indicaciones.
class TratamientoForm(forms.ModelForm):

    class Meta:
        model = Tratamiento

        fields = [
            "descripcion",
            "indicaciones",
        ]

        widgets = {
            "descripcion": forms.Textarea(
                attrs={
                    "class": "form-control",
                    "rows": 2,
                }
            ),
            "indicaciones": forms.Textarea(
                attrs={
                    "class": "form-control",
                    "rows": 2,
                }
            ),
        }


# Agrupa varios formularios de diagnóstico y revisa que cumplan las reglas.
class BaseDiagnosticoFormSet(BaseInlineFormSet):

    # Comprueba que haya diagnósticos y exactamente uno esté marcado como principal.
    def clean(self):
        super().clean()

        if any(self.errors):
            return

        diagnosticos = []

        for form in self.forms:

            if not hasattr(
                form,
                "cleaned_data"
            ):
                continue

            descripcion = (
                form.cleaned_data.get(
                    "descripcion"
                )
            )

            if descripcion:
                diagnosticos.append(
                    form.cleaned_data
                )

        if not diagnosticos:
            raise forms.ValidationError(
                "Debes registrar al menos "
                "un diagnóstico."
            )

        principales = sum(
            1
            for diagnostico in diagnosticos
            if diagnostico.get("principal")
        )

        if principales != 1:
            raise forms.ValidationError(
                "Debes seleccionar exactamente "
                "un diagnóstico principal."
            )


# Permite capturar varios diagnósticos relacionados con una consulta.
DiagnosticoFormSet = inlineformset_factory(
    Consulta,
    Diagnostico,
    form=DiagnosticoForm,
    formset=BaseDiagnosticoFormSet,
    extra=1,
    can_delete=False,
)


# Permite capturar varios tratamientos relacionados con una consulta.
TratamientoFormSet = inlineformset_factory(
    Consulta,
    Tratamiento,
    form=TratamientoForm,
    extra=1,
    can_delete=False,
)