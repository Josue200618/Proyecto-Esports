from django.db import models
from .plataforma import Plataforma

class ControlUnidad(models.Model):
    codigo_unico = models.CharField(max_length=50, unique=True)
    numero_serie = models.CharField(max_length=100, unique=True)
    plataforma = models.ForeignKey(Plataforma, on_delete=models.CASCADE)
    tipo = models.CharField(max_length=50)

    def __str__(self):
        return f"{self.tipo} - {self.numero_serie}"

    class Meta:
        db_table = 'ControlUnidad'
