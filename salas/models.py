from django.db import models
from django.utils import timezone
from datetime import timedelta

class Sala(models.Model):
    nombre = models.CharField(max_length=100)
    capacidad = models.IntegerField()
    disponible = models.BooleanField(default=True)
    
    def __str__(self):
        return self.nombre

class Reserva(models.Model):
    nombre_persona = models.CharField(max_length=100)
    sala = models.ForeignKey(Sala, on_delete=models.CASCADE)
    fecha_inicio = models.DateTimeField(default=timezone.now)
    fecha_fin = models.DateTimeField()
    
    def save(self, *args, **kwargs):
        # 2 horas automáticas
        if not self.fecha_fin:
            self.fecha_fin = self.fecha_inicio + timedelta(hours=2)
        super().save(*args, **kwargs)
    
    def __str__(self):
        return f"{self.nombre_persona} - {self.sala.nombre}"