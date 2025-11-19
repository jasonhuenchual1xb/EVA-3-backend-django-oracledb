from django.contrib import admin
from .models import Sala, Reserva

# Register your models here.
class SalaAdmin(admin.ModelAdmin):
    # Columnas que se ven en la lista
    list_display = ['nombre', 'capacidad', 'esta_habilitada', 'estado_actual']
    
    # Filtro lateral para ver rápido cuáles están dadas de baja
    list_filter = ['esta_habilitada']
    
    # Buscador por nombre
    search_fields = ['nombre']

class ReservaAdmin(admin.ModelAdmin):
    list_display = ['rut', 'sala', 'fecha_inicio', 'fecha_termino']
    
    # Filtro para ver reservas por sala
    list_filter = ['sala', 'fecha_inicio']
    
    # Para buscar rápido un RUT específico
    search_fields = ['rut']
    
    # Dejamos las fechas solo lectura para que no se manipulen manualmente 
    # y se respete la lógica de los 2 minutos del modelo.
    readonly_fields = ['fecha_inicio', 'fecha_termino']

# Registramos los modelos
admin.site.register(Sala, SalaAdmin)
admin.site.register(Reserva, ReservaAdmin)
