# Define los datos personales, expedientes clínicos y antecedentes de los pacientes.
from django.db import models

# Representa los datos personales y de contacto de cada paciente.
class Paciente(models.Model):

    # Define las opciones disponibles para el campo sexo.
    class Sexo(models.TextChoices):
        MASCULINO = "M", "Masculino"
        FEMENINO = "F", "Femenino"
        OTRO = "O", "Otro"
        NO_ESPECIFICADO = "N", "No especificado"

    # Guarda el número único del expediente, que se asigna automáticamente.
    numero_expediente = models.CharField(
        "número de expediente",
        max_length=15,
        unique=True,
        blank=True,
        null=True,
        editable=False
    )

    nombres = models.CharField(
        "nombre(s)",
        max_length=100
    )

    apellido_paterno = models.CharField(
        "apellido paterno",
        max_length=80
    )

    apellido_materno = models.CharField(
        "apellido materno",
        max_length=80,
        blank=True
    )

    fecha_nacimiento = models.DateField(
        "fecha de nacimiento"
    )

    sexo = models.CharField(
        "sexo",
        max_length=1,
        choices=Sexo.choices
    )

    telefono = models.CharField(
        "teléfono",
        max_length=15,
        blank=True
    )

    correo = models.EmailField(
        "correo electrónico",
        blank=True
    )

    direccion = models.TextField(
        "dirección",
        blank=True
    )

    contacto_emergencia = models.CharField(
        "contacto de emergencia",
        max_length=150,
        blank=True
    )

    telefono_emergencia = models.CharField(
        "teléfono de emergencia",
        max_length=15,
        blank=True
    )

    activo = models.BooleanField(
        "activo",
        default=True
    )

    fecha_registro = models.DateTimeField(
        "fecha de registro",
        auto_now_add=True
    )

    fecha_actualizacion = models.DateTimeField(
        "última actualización",
        auto_now=True
    )

    class Meta:
        verbose_name = "paciente"
        verbose_name_plural = "pacientes"
        ordering = [
            "apellido_paterno",
            "apellido_materno",
            "nombres"
        ]

    # Permite obtener el nombre completo sin guardar otro campo en la base de datos.
    @property
    def nombre_completo(self):
        partes = [
            self.nombres,
            self.apellido_paterno,
            self.apellido_materno
        ]

        return " ".join(
            parte for parte in partes if parte
        )

    # Guarda al paciente y, cuando es nuevo, genera su número de expediente.
    def save(self, *args, **kwargs):
        es_nuevo = self._state.adding

        super().save(*args, **kwargs)

        if es_nuevo and not self.numero_expediente:
            numero = f"EXP-{self.pk:06d}"

            type(self).objects.filter(
                pk=self.pk
            ).update(
                numero_expediente=numero
            )

            self.numero_expediente = numero

    def __str__(self):
        return f"{self.numero_expediente} - {self.nombre_completo}"


# Representa el expediente clínico único de cada paciente.
class ExpedienteClinico(models.Model):

    class TipoSanguineo(models.TextChoices):
        A_POSITIVO = "A+", "A+"
        A_NEGATIVO = "A-", "A-"
        B_POSITIVO = "B+", "B+"
        B_NEGATIVO = "B-", "B-"
        AB_POSITIVO = "AB+", "AB+"
        AB_NEGATIVO = "AB-", "AB-"
        O_POSITIVO = "O+", "O+"
        O_NEGATIVO = "O-", "O-"

    # Establece que cada paciente tiene como máximo un expediente clínico.
    paciente = models.OneToOneField(
        Paciente,
        on_delete=models.PROTECT,
        related_name="expediente",
        verbose_name="paciente"
    )

    tipo_sanguineo = models.CharField(
        "tipo sanguíneo",
        max_length=3,
        choices=TipoSanguineo.choices,
        blank=True
    )

    observaciones_generales = models.TextField(
        "observaciones generales",
        blank=True
    )

    fecha_creacion = models.DateTimeField(
        "fecha de creación",
        auto_now_add=True
    )

    fecha_actualizacion = models.DateTimeField(
        "última actualización",
        auto_now=True
    )

    class Meta:
        verbose_name = "expediente clínico"
        verbose_name_plural = "expedientes clínicos"

    def __str__(self):
        return f"Expediente de {self.paciente.nombre_completo}"


# Guarda alergias, enfermedades y otros antecedentes del expediente.
class AntecedenteClinico(models.Model):

    class TipoAntecedente(models.TextChoices):
        ALERGIA = "ALERGIA", "Alergia"
        ENFERMEDAD_CRONICA = (
            "ENFERMEDAD_CRONICA",
            "Enfermedad crónica"
        )
        PERSONAL = (
            "PERSONAL",
            "Antecedente personal"
        )
        FAMILIAR = (
            "FAMILIAR",
            "Antecedente familiar"
        )
        MEDICAMENTO_ACTUAL = (
            "MEDICAMENTO_ACTUAL",
            "Medicamento actual"
        )
        OTRO = "OTRO", "Otro"

    # Relaciona cada antecedente con el expediente al que pertenece.
    expediente = models.ForeignKey(
        ExpedienteClinico,
        on_delete=models.CASCADE,
        related_name="antecedentes",
        verbose_name="expediente"
    )

    tipo = models.CharField(
        "tipo de antecedente",
        max_length=30,
        choices=TipoAntecedente.choices
    )

    descripcion = models.TextField(
        "descripción"
    )

    activo = models.BooleanField(
        "activo",
        default=True
    )

    fecha_registro = models.DateTimeField(
        "fecha de registro",
        auto_now_add=True
    )

    fecha_actualizacion = models.DateTimeField(
        "última actualización",
        auto_now=True
    )

    class Meta:
        verbose_name = "antecedente clínico"
        verbose_name_plural = "antecedentes clínicos"
        ordering = [
            "tipo",
            "-fecha_registro"
        ]

    def __str__(self):
        return (
            f"{self.get_tipo_display()} - "
            f"{self.expediente.paciente.nombre_completo}"
        )