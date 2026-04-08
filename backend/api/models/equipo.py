from django.db import models
from .juego import Juego

class Equipo(models.Model):
    codigo_unico = models.CharField(max_length=50, unique=True)
    nombre = models.CharField(max_length=100)
    juego = models.ForeignKey(Juego, on_delete=models.SET_NULL, null=True, related_name='equipos')
    horas_juego = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    nivel = models.IntegerField(default=0)

    def calcular_nivel(self):
        # Suma trofeos de los atletas del equipo y actualiza nivel
        total_puntos = sum(atleta.puntos_totales for atleta in self.atletas.all())
        self.nivel = total_puntos // 100
        self.save()

    def asignar_atleta(self, usuario):
        usuario.equipo = self
        usuario.save()

    def __str__(self):
        return self.nombre
        
    class Meta:
        db_table = 'Equipo'
