from django.urls import path # Importamos el módulo path, fundamental para definir rutas
from . import views # Importamos las vistas (funciones lógicas) de esta app

# Define el listado de patrones de URL para la aplicación 'core'
urlpatterns = [
    # Patrón de URL 1: Página Principal
    # path('', views.home, name='home')
    # - path(''): Define la URL raíz de esta aplicación (ej: /reservas_salas/core/)
    # - views.home: La función de vista que se ejecutará al acceder a esta ruta.
    # - name='home': Define un nombre único para esta URL. Se usa en los templates (ej: {% url 'home' %})
    path('', views.home, name='home'),

    # Patrón de URL 2: Detalle de la Sala y Reserva
    # path('sala/<int:sala_id>/', views.detalle_sala, name='detalle_sala')
    # - 'sala/': Es el prefijo de la ruta.
    # - <int:sala_id>: Es un CONVERTIDOR. Captura un valor entero (int) desde la URL 
    #   (ej: el número 3 si la URL es /sala/3/) y lo pasa como argumento 'sala_id' a la vista.
    # - views.detalle_sala: La función que maneja tanto la visualización (GET) como el guardado de la reserva (POST).
    path('sala/<int:sala_id>/', views.detalle_sala, name='detalle_sala'),
]