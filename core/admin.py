from django.contrib import admin
from .models import Sala, Reserva

# Configuración personalizada para la gestión del modelo SALA
class SalaAdmin(admin.ModelAdmin):
    # list_display: Controla las columnas visibles en la vista de lista del Administrador.
    # Incluye el campo 'estado_actual' (una propiedad calculada en models.py) para supervisión en tiempo real.
    list_display = ['nombre', 'capacidad', 'esta_habilitada', 'estado_actual']
    
    # list_filter: Crea un panel lateral para filtrar rápidamente el inventario.
    # Permite al administrador ver qué salas están HABILITADAS o DESHABILITADAS para mantenimiento.
    list_filter = ['esta_habilitada']
    
    # search_fields: Permite buscar registros escribiendo en la barra de búsqueda superior.
    search_fields = ['nombre']

# Configuración personalizada para la gestión del modelo RESERVA
class ReservaAdmin(admin.ModelAdmin):
    # Columnas visibles en el listado de reservas.
    list_display = ['rut', 'sala', 'fecha_inicio', 'fecha_termino']
    
    # list_filter: Permite filtrar reservas por sala específica o por fecha de inicio.
    list_filter = ['sala', 'fecha_inicio']
    
    # search_fields: Permite buscar reservas por el identificador del usuario (RUT).
    search_fields = ['rut']
    
    # readonly_fields: Campos que el administrador puede ver, pero no modificar.
    # Esto protege la lógica de negocio, asegurando que la 'fecha_termino' siempre 
    # se calcule automáticamente a los 2 minutos, tal como está definido en models.py.
    readonly_fields = ['fecha_inicio', 'fecha_termino']

# Registro final de los Modelos
# Es necesario para que Django muestre las opciones 'Salas' y 'Reservas' en el panel de Administración.
admin.site.register(Sala, SalaAdmin)
admin.site.register(Reserva, ReservaAdmin)