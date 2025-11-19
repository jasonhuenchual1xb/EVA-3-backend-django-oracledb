from django.shortcuts import render, get_object_or_404, redirect
from .models import Sala, Reserva
from .forms import ReservaForm
from django.utils import timezone

def home(request):
    # Traemos todas las salas para el listado principal
    salas = Sala.objects.all()
    
    context = {
        'salas': salas
    }
    
    return render(request, 'core/home.html', context)

def detalle_sala(request, sala_id):
    # Buscamos la sala, si ponen un ID que no existe tira error 404
    sala = get_object_or_404(Sala, id=sala_id)
    
    context = {}

    # Lógica para guardar la reserva
    if request.method == "POST":
        form = ReservaForm(request.POST)

        if form.is_valid():
            # OJO: Validamos que la sala siga disponible antes de guardar 
            # (por si alguien reservó justo en el mismo segundo)
            if sala.estado_actual == "Disponible":
                # Guardamos pero sin enviar a la BD aun para asignarle la sala
                nueva_reserva = form.save(commit=False)
                nueva_reserva.sala = sala
                nueva_reserva.save()
                
                # Volvemos al home para que vean que cambió el estado
                return redirect('home')
            else:
                # Si la sala estaba ocupada, mandamos error manual
                form.add_error(None, "Lo sentimos, la sala ya está reservada.")
        else:
            # Si el RUT está mal o faltan datos
            context['errores'] = form.errors
    else:
        # Si entran normal (GET), el formulario va vacío
        form = ReservaForm()

    # Pasamos todo al template
    context['form'] = form
    context['sala'] = sala
    
    # Necesitamos saber si hay reserva activa para mostrar la hora de termino
    ahora = timezone.now()
    reserva_ocupada = Reserva.objects.filter(
        sala=sala, 
        fecha_inicio__lte=ahora, 
        fecha_termino__gte=ahora
    ).first()
    
    context['reserva_activa'] = reserva_ocupada

    return render(request, "core/detalle_sala.html", context)