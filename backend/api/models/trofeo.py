from django.db import models
from .juego import Juego
from .equipo import Equipo

class Trofeo(models.Model):
    codigo_unico = models.CharField(max_length=50, unique=True)
    nombre = models.CharField(max_length=100)
    puntos = models.IntegerField(default=0)
    juego = models.ForeignKey(Juego, on_delete=models.CASCADE, related_name='trofeos_juego')
    equipos = models.ManyToManyField(Equipo, related_name='trofeos_equipo', db_table='Equipo_Trofeo')

    def __str__(self):
        return self.nombre

    class Meta:
        db_table = 'Trofeo'
