from django.db import models
from django.utils import timezone
from .juego import Juego
from .usuario import Usuario

class SesionEntrenamiento(models.Model):
    ESTADOS = [
        ('Agendada', 'Agendada'),
        ('En Curso', 'En Curso'),
        ('Cancelada', 'Cancelada'),
        ('Cerrada', 'Cerrada')
    ]
    codigo_unico = models.CharField(max_length=50, unique=True)
    fecha = models.DateField()
    hora_inicio = models.TimeField()
    hora_fin = models.TimeField()
    juego = models.ForeignKey(Juego, on_delete=models.CASCADE)
    arbitro = models.ForeignKey(Usuario, on_delete=models.CASCADE)
    estado = models.CharField(max_length=20, choices=ESTADOS, default='Agendada')
    puntos_experiencia = models.IntegerField(default=0)
    motivo_cancelacion = models.CharField(max_length=255, null=True, blank=True)
    hora_real_inicio = models.TimeField(null=True, blank=True)

    def iniciar_sesion(self):
        self.estado = 'En Curso'
        self.hora_real_inicio = timezone.now().time()
        self.save()

    def cancelar_sesion(self, motivo):
        self.estado = 'Cancelada'
        self.motivo_cancelacion = motivo
        self.save()

    def cerrar_sesion(self):
        self.estado = 'Cerrada'
        self.puntos_experiencia += 20  
        self.save()

    def __str__(self):
        return self.codigo_unico

    class Meta:
        db_table = 'SesionEntrenamiento'
