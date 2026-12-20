# Define los formularios para pacientes, expedientes y antecedentes.
from django import forms

from .models import (
    Paciente,
    ExpedienteClinico,
    AntecedenteClinico,
)

# Formulario para registrar y actualizar los datos personales del paciente.
class PacienteForm(forms.ModelForm):

    # Indica el modelo, los campos y los controles que se mostrarán.
    class Meta:
        model = Paciente

        fields = [
            "nombres",
            "apellido_paterno",
            "apellido_materno",
            "fecha_nacimiento",
            "sexo",
            "telefono",
            "correo",
            "direccion",
            "contacto_emergencia",
            "telefono_emergencia",
            "activo",
        ]

        widgets = {
            "fecha_nacimiento": forms.DateInput(
                attrs={"type": "date"}
            ),
            "direccion": forms.Textarea(
                attrs={"rows": 3}
            ),
        }

    # Aplica clases visuales a los campos del formulario.
    def __init__(self, *args, **kwargs):

        super().__init__(*args, **kwargs)

        for field_name, field in self.fields.items():

            if isinstance(
                field.widget,
                forms.CheckboxInput
            ):
                field.widget.attrs["class"] = "form-check-input"

            else:
                field.widget.attrs["class"] = "form-control"

# Formulario para editar la información general del expediente clínico.
class ExpedienteClinicoForm(forms.ModelForm):

    class Meta:
        model = ExpedienteClinico

        fields = [
            "tipo_sanguineo",
            "observaciones_generales",
        ]

        widgets = {
            "tipo_sanguineo": forms.Select(
                attrs={
                    "class": "form-select"
                }
            ),
            "observaciones_generales": forms.Textarea(
                attrs={
                    "class": "form-control",
                    "rows": 4,
                }
            ),
        }

# Formulario para registrar o actualizar un antecedente clínico.
class AntecedenteClinicoForm(forms.ModelForm):

    class Meta:
        model = AntecedenteClinico

        fields = [
            "tipo",
            "descripcion",
            "activo",
        ]

        widgets = {
            "tipo": forms.Select(
                attrs={
                    "class": "form-select"
                }
            ),
            "descripcion": forms.Textarea(
                attrs={
                    "class": "form-control",
                    "rows": 3,
                }
            ),
            "activo": forms.CheckboxInput(
                attrs={
                    "class": "form-check-input"
                }
            ),
        }