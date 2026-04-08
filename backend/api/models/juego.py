from django.db import models
from .plataforma import Plataforma

class Juego(models.Model):
    codigo_unico = models.CharField(max_length=50, unique=True)
    nombre = models.CharField(max_length=150)
    calificacion_esrb = models.CharField(max_length=10)
    estudio_desarrollador = models.CharField(max_length=150)
    plataformas_disponibles = models.ManyToManyField(Plataforma, related_name='juegos', db_table='Juego_Plataforma')
    numero_jugadores = models.IntegerField(default=1)
    tipo = models.CharField(max_length=20, choices=[('Físico', 'Físico'), ('Digital', 'Digital')])
    existencias = models.IntegerField(default=0)

    def registrar_existencia(self):
        self.existencias += 1
        self.save()

    def __str__(self):
        return self.nombre

    class Meta:
        db_table = 'Juego'
