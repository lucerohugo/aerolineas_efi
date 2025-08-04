from django import forms
from gestion.models import Pasajero, Reserva, Asiento

class PasajeroForm(forms.ModelForm):
    class Meta:
        model = Pasajero
        fields = ['nombre', 'documento', 'email', 'telefono', 'fecha_nacimiento', 'tipo_documento']

class ReservaForm(forms.Form):
    asiento_id = forms.IntegerField(widget=forms.HiddenInput)
    vuelo_id = forms.IntegerField(widget=forms.HiddenInput)
    pasajero = PasajeroForm()
