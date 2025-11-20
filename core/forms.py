from django import forms
from .models import Reserva
from django.core.exceptions import ValidationError
import re # Módulo estándar para manejar la validación de formato (RegEx)

# Heredamos de ModelForm para vincular el formulario directamente al modelo Reserva
class ReservaForm(forms.ModelForm):
    class Meta:
        model = Reserva
        # Definición de campos: Solo requerimos la entrada del RUT. 
        # Los campos 'sala', 'fecha_inicio' y 'fecha_termino' se gestionan en la vista y el modelo.
        fields = ['rut'] 
        
        # Uso de Widgets para control visual (front-end)
        widgets = {
            'rut': forms.TextInput(attrs={
                'class': 'form-control', # Clase Bootstrap para integración de estilo y responsividad
                'placeholder': 'Ej: 12345678-9' # Placeholder para guiar al usuario
            })
        }
        # Etiquetas personalizadas para el campo RUT
        labels = {
            'rut': 'Ingrese su RUT para confirmar' 
        }

    # Método de limpieza específica para el campo 'rut'. 
    # Este método de validación se ejecuta automáticamente antes de 'is_valid()'.
    def clean_rut(self):
        # 1. Obtención del dato y normalización
        rut = self.cleaned_data.get('rut', '')
        
        # Eliminamos espacios en blanco y convertimos a mayúsculas para simplificar la validación.
        rut_limpio = rut.strip().upper()

        # --- Validación de Formato (Reglas de prototipo) ---
        
        # Regla A: Prohibido usar puntos (Validación de Caracteres no deseados)
        # Esto asegura que el campo no contenga separadores de miles no admitidos en el prototipo.
        if '.' in rut_limpio:
             raise ValidationError("Por favor, escriba el RUT sin puntos.")

        # Regla B: Validación de Estructura mediante Expresiones Regulares (RegEx)
        # r'^\d+-[\dK]$' valida el formato estricto Cuerpo-Guion-DV,
        # aceptando cualquier cantidad de dígitos (\d+) en el cuerpo,
        # seguido de un guion (-), y terminando con un dígito o 'K' ([\dK]).
        # Se omite la validación Módulo 11 para permitir datos ficticios de prueba.
        if not re.match(r'^\d+-[\dK]$', rut_limpio):
             # Se lanza la excepción que Django captura y muestra en el template (detalle_sala.html)
             raise ValidationError("El formato debe ser sin puntos y con guion (Ej: 12345678-9)")

        # Si la validación de formato es exitosa, se retorna el valor limpio para el modelo.
        return rut_limpio