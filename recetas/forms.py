# Define los formularios para crear recetas y agregar sus medicamentos.
from django import forms
from django.forms import (
    BaseInlineFormSet,
    inlineformset_factory,
)

from .models import (
    Receta,
    DetalleReceta,
)


# Formulario para las indicaciones generales de la receta.
class RecetaForm(forms.ModelForm):

    class Meta:
        model = Receta

        fields = [
            "indicaciones_generales",
        ]

        widgets = {
            "indicaciones_generales": forms.Textarea(
                attrs={
                    "class": "form-control",
                    "rows": 3,
                    "placeholder": (
                        "Indicaciones generales para el paciente"
                    ),
                }
            ),
        }


# Formulario para capturar los datos de cada medicamento.
class DetalleRecetaForm(forms.ModelForm):

    class Meta:
        model = DetalleReceta

        fields = [
            "medicamento",
            "presentacion",
            "dosis",
            "via_administracion",
            "frecuencia",
            "duracion",
            "indicaciones",
        ]

        widgets = {
            "medicamento": forms.TextInput(
                attrs={"class": "form-control"}
            ),
            "presentacion": forms.TextInput(
                attrs={"class": "form-control"}
            ),
            "dosis": forms.TextInput(
                attrs={"class": "form-control"}
            ),
            "via_administracion": forms.TextInput(
                attrs={"class": "form-control"}
            ),
            "frecuencia": forms.TextInput(
                attrs={"class": "form-control"}
            ),
            "duracion": forms.TextInput(
                attrs={"class": "form-control"}
            ),
            "indicaciones": forms.Textarea(
                attrs={
                    "class": "form-control",
                    "rows": 2,
                }
            ),
        }


# Agrupa los formularios de medicamentos y comprueba que haya al menos uno.
class BaseDetalleRecetaFormSet(
    BaseInlineFormSet
):

    # Revisa que se haya escrito por lo menos un medicamento.
    def clean(self):
        super().clean()

        if any(self.errors):
            return

        detalles_validos = 0

        for form in self.forms:

            if not hasattr(
                form,
                "cleaned_data"
            ):
                continue

            medicamento = (
                form.cleaned_data.get(
                    "medicamento"
                )
            )

            if medicamento:
                detalles_validos += 1

        if detalles_validos == 0:
            raise forms.ValidationError(
                "Debes registrar al menos "
                "un medicamento."
            )


# Permite agregar varios medicamentos a una misma receta.
DetalleRecetaFormSet = inlineformset_factory(
    Receta,
    DetalleReceta,
    form=DetalleRecetaForm,
    formset=BaseDetalleRecetaFormSet,
    extra=1,
    can_delete=False,
)