#core/urls.py
from django.urls import path
from . import views

urlpatterns = [
    # Ruta para la página principal (donde está la tabla de salas)
    path('', views.home, name='home'),

    # Ruta para ver el detalle y reservar. 
    # <int:sala_id> captura el ID de la sala y lo manda a la vista.
    path('sala/<int:sala_id>/', views.detalle_sala, name='detalle_sala'),
]