from django.db import models
from django.utils import timezone
from datetime import timedelta
# Create your models here.
class Sala(models.Model):
    nombre = models.CharField(max_length=50)
    capacidad = models.PositiveIntegerField()
    # Para que el admin pueda "bajar" una sala sin borrarla
    esta_habilitada = models.BooleanField(default=True, verbose_name="¿Habilitada?")

    def __str__(self):
        return f"{self.nombre} ({self.capacidad} pers.)"

    # Propiedad para saber rápido si está ocupada o no
    @property
    def estado_actual(self):
        ahora = timezone.now()
        
        # Buscamos si existe alguna reserva que choque con la hora actual
        reservas_activas = Reserva.objects.filter(
            sala=self,
            fecha_inicio__lte=ahora,   # Empezó antes de ahora
            fecha_termino__gte=ahora   # Y termina después de ahora
        )

        if reservas_activas.exists():
            return "Reservada"
        return "Disponible"

class Reserva(models.Model):
    sala = models.ForeignKey(Sala, on_delete=models.CASCADE)
    rut = models.CharField(max_length=12)  # Ej: 12.345.678-9
    fecha_inicio = models.DateTimeField(default=timezone.now)
    fecha_termino = models.DateTimeField(blank=True, null=True)

    def save(self, *args, **kwargs):
        # Si no viene fecha de término, la calculamos automática
        if not self.fecha_termino:
            # REQUERIMIENTO: Simular 2 horas, pero usar 2 minutos para la demo
            self.fecha_termino = self.fecha_inicio + timedelta(minutes=2)
            
        super().save(*args, **kwargs)

    def __str__(self):
        return f"Reserva de {self.rut} en {self.sala}"