from django import forms
from .models import Reserva

class ReservaForm(forms.ModelForm):
    class Meta:
        model = Reserva
        fields = ['rut'] # Solo pedimos el RUT, el resto es automático
        
        # Estilos para que se vea bien con Bootstrap
        widgets = {
            'rut': forms.TextInput(attrs={
                'class': 'form-control', 
                'placeholder': 'Ej: 11.222.333-4'
            })
        }
        labels = {
            'rut': 'Ingrese RUT del solicitante'
        }