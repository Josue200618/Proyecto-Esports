from django.db import models
from .equipo import Equipo
from .trofeo import Trofeo

class Usuario(models.Model):
    TIPOS_USUARIO = [
        ('Entrenador', 'Entrenador'),
        ('Atleta', 'Atleta'),
        ('Administrativo', 'Administrativo'),
        ('Proveedor', 'Proveedor'),
        ('Otro', 'Otro')
    ]

    codigo_unico = models.CharField(max_length=50, unique=True)
    tipo_documento = models.CharField(max_length=20)
    numero_documento = models.CharField(max_length=50, unique=True)
    nombre_completo = models.CharField(max_length=200)
    edad = models.IntegerField(null=True, blank=True)
    sexo = models.CharField(max_length=20, null=True, blank=True)
    comuna = models.CharField(max_length=100, null=True, blank=True)
    barrio = models.CharField(max_length=100, null=True, blank=True)
    direccion = models.CharField(max_length=255, null=True, blank=True)
    telefonos = models.CharField(max_length=255, null=True, blank=True)
    redes_sociales = models.CharField(max_length=255, null=True, blank=True)
    tipo_usuario = models.CharField(max_length=50, choices=TIPOS_USUARIO)
    nickname = models.CharField(max_length=50, unique=True, null=True, blank=True)
    password_hash = models.CharField(max_length=255)
    padre_acudiente = models.ForeignKey('self', on_delete=models.SET_NULL, null=True, blank=True)
    equipo = models.ForeignKey(Equipo, on_delete=models.SET_NULL, null=True, blank=True, related_name='atletas')
    trofeos = models.ManyToManyField(Trofeo, related_name='usuarios', db_table='Usuario_Trofeo')
    puntos_totales = models.IntegerField(default=0)

    def asignar_trofeo(self, trofeo):
        self.trofeos.add(trofeo)
        self.puntos_totales += trofeo.puntos
        self.save()

    def __str__(self):
        return self.nombre_completo

    class Meta:
        db_table = 'Usuario'
