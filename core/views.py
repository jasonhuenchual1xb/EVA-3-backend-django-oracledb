from django.shortcuts import render, get_object_or_404, redirect
from .models import Sala, Reserva
from .forms import ReservaForm
from django.utils import timezone

# Vista principal (home) - Patrón de listado (GET)
def home(request):
    # la Lógica del Modelo: Se aplica un filtro estricto.
    # Solo traemos las salas que el administrador marcó como 'esta_habilitada=True'.
    # Esto cumple el requisito de que las salas deshabilitadas no aparezcan al usuario.
    salas = Sala.objects.filter(esta_habilitada=True)
    
    context = {
        'salas': salas # Pasa la lista de salas filtradas al template para la iteración
    }
    
    # retorna el Renderizado de la consulta usando el template home.html
    return render(request, 'core/home.html', context)

# Vista de detalle y gestión de reserva (GET/POST)
def detalle_sala(request, sala_id):
    # Consulta de Objeto: Obtenemos el objeto Sala específico por su ID.
    # get_object_or_404 actúa como protección: si la sala no existe O está deshabilitada, 
    # Django lanza un error 404, protegiendo la lógica de negocio.
    sala = get_object_or_404(Sala, id=sala_id, esta_habilitada=True)

    context = {} # Diccionario inicial para pasar datos al template

    # Lógica de Interacción (POST) - Manejo del formulario de reserva
    if request.method == "POST":
        form = ReservaForm(request.POST)

        # Validación del Formulario: Se ejecuta el método clean_rut() de forms.py
        if form.is_valid():
            
            # Freno de Seguridad Crítico (Evitar Overbooking)
            # se Revalida la disponibilidad EN ESTE MOMENTO (en la última milésima de segundo)
            if sala.estado_actual == "Disponible":
                
                # 1. Creación de la Reserva: Guardamos el formulario, pero no lo enviamos a la BD (commit=False)
                nueva_reserva = form.save(commit=False)
                # 2. Asignación de Objeto: Le asignamos la instancia de la Sala a la Reserva
                nueva_reserva.sala = sala
                # 3. Persistencia de Datos: Guardamos en la base de datos Oracle. 
                # Esto dispara la lógica de los 2 minutos en models.py.
                nueva_reserva.save()
                
                # Redirección: Volvemos al home para que el usuario vea el cambio de estado en la tabla.
                return redirect('home')
            else:
                # Caso de Error Lógico: La sala fue reservada por otro usuario.
                # Se agrega un error de campo que se muestra en el template.
                form.add_error(None, "Lo sentimos, la sala ya está reservada.")
        else:
            # Caso de Error de Validación: El RUT no cumplió las reglas de formato.
            context['errores'] = form.errors
    
    # Lógica de la Interacción (GET) - Carga inicial de la página
    else:
        # Se instancia el formulario ModelForm vacío, listo para ser renderizado.
        form = ReservaForm()

    # Paso de Datos al Contexto
    context['form'] = form
    context['sala'] = sala
    
    # Consulta Dinámica para el Template (Mostrar hora de liberación)
    ahora = timezone.now()
    reserva_ocupada = Reserva.objects.filter(
        sala=sala, 
        fecha_inicio__lte=ahora, # la reserva ya comenzó
        fecha_termino__gte=ahora # la reserva aún no termina
    ).first()
    
    context['reserva_activa'] = reserva_ocupada

    # retorna el Renderizado de la consulta. en este caso Retorna el template,
    #  pasando la sala, el formulario y el estado de reserva.
    return render(request, "core/detalle_sala.html", context)