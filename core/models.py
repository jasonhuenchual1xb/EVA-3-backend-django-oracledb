from django.db import models
from django.utils import timezone # Esto es para manejar fechas y horas con zona horaria
from datetime import timedelta # Para realizar cálculos de tiempo (la suma de 2 minutos)

# --- MODELO PRINCIPAL: SALA--
class Sala(models.Model):
    # Nombre de la sala, con un límite de 50 caracteres para la base de datos (VARCHAR(50))
    nombre = models.CharField(max_length=50)
    # Capacidad, asegurando que solo se ingresen números positivos
    capacidad = models.PositiveIntegerField()
    # Campo de gestión administrativa: Si está activa "True" o en mantenimiento "False".
    # Este campo es el 'interruptor maestro' que el admin controla.
    esta_habilitada = models.BooleanField(default=True, verbose_name="¿Habilitada?")

    def __str__(self):
        # Representación legible del objeto, útil en el panel de administrador
        return f"{self.nombre} ({self.capacidad} pers.)"

    # Propiedad Calculada: Define el estado real de la sala en tiempo de ejecución.
    # Se usa el decorador @property para que se acceda como un atributo normal (ej: sala.estado_actual)
    @property
    def estado_actual(self):
        # PASO 1: VERIFICACIÓN DE PRIORIDAD (Mantenimiento)
        # Si el administrador ha deshabilitado la sala (esta_habilitada=False), 
        # devolvemos el estado final inmediatamente, sin consultar el calendario.
        if not self.esta_habilitada:
            return "No Disponible"

        # PASO 2: VERIFICACIÓN DE OCUPACIÓN (Reserva Activa)
        # Obtenemos el tiempo actual con la zona horaria configurada en settings.py
        ahora = timezone.now()
        
        # Consulta de Ocupación: Buscamos reservas activas para esta sala.
        # Condición: La reserva debe haber empezado (fecha_inicio <= ahora) 
        # Y no debe haber terminado todavía (fecha_termino >= ahora).
        reservas_activas = Reserva.objects.filter(
            sala=self,
            fecha_inicio__lte=ahora,   
            fecha_termino__gte=ahora 
        )

        # Si se encuentra al menos una reserva activa, la sala está ocupada
        if reservas_activas.exists():
            return "Reservada"
            
        # Si no está deshabilitada y no está reservada, está libre.
        return "Disponible"

# --- MODELO RELACIONAL: RESERVA ---
class Reserva(models.Model):
    # Relación ForeignKey: Una sala puede tener muchas reservas.
    # on_delete=models.CASCADE: Si borro una Sala, se borran todas sus Reservas (integridad referencial).
    sala = models.ForeignKey(Sala, on_delete=models.CASCADE)
    # El RUT ES el Identificador de la persona que reserva (max_length=12 para incluir guion)
    rut = models.CharField(max_length=12)  
    # La hora de inicio es automática al momento de la creación de la reserva
    fecha_inicio = models.DateTimeField(default=timezone.now)
    # La hora de término será calculada. (blank=True, null=True permite que el campo esté vacío al inicio)
    fecha_termino = models.DateTimeField(blank=True, null=True)

    # Override del método save() - Se ejecuta antes de guardar en la BD
    def save(self, *args, **kwargs):
        # LÓGICA DE NEGOCIO: Asignación automática de tiempo
        # Solo calculamos la fecha_termino si el campo está vacío (es decir, es una nueva reserva).
        if not self.fecha_termino:
            # REQUERIMIENTO La duración máxima es de 2 horas, pero aquí adjunto
            # Implementacion de una simulación de 2 MINUTOS para facilitar las pruebas.
            self.fecha_termino = self.fecha_inicio + timedelta(minutes=2)
            
        # Llamamos al método save() original para que se guarde en la base de datos Oracle
        super().save(*args, **kwargs)

    def __str__(self):
        # Representación legible para el administrador
        return f"Reserva de {self.rut} en {self.sala}"