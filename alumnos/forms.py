from datetime import date
from django import forms
from .models import Alumno


class AlumnoForm(forms.ModelForm):
    class Meta:
        model = Alumno
        fields = ['matricula', 'nombre', 'apellidos', 'fecha_nacimiento', 'grupo']
        widgets = {
            'fecha_nacimiento': forms.DateInput(attrs={'type': 'date'}),
        }
        error_messages = {
            'matricula': {
                'unique': "No puedes poner matrículas repetidas.",
            },
        }

    def clean_fecha_nacimiento(self):
        fecha = self.cleaned_data.get('fecha_nacimiento')
        if fecha and fecha > date.today():
            raise forms.ValidationError("La fecha de nacimiento no puede ser una fecha futura.")
        return fecha