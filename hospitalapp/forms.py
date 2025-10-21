from django import forms
from django.core.validators import MinLengthValidator, MinValueValidator



class citaPaciente(forms.Form):
    name = forms.CharField(max_length=20, label="Nombre")
    surname = forms.CharField(max_length=50, label="Apellidos")
    dni = forms.CharField(validators=[MinLengthValidator(9)], max_length=9)
    date = forms.DateField()
    hour = forms.TimeField()
    treatment = forms.BooleanField(initial=False, required=False)
    nameTreatment = forms.CharField(max_length=200, required=False)
    quantity = forms.IntegerField(required=False, validators=[MinValueValidator(1)])
    
