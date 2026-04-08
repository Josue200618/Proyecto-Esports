import os

files = {}
files['plataforma.py'] = """from django.db import models

class Plataforma(models.Model):
    codigo_unico = models.CharField(max_length=50, unique=True)
    nombre = models.CharField(max_length=100)
    marca = models.CharField(max_length=100)

    def __str__(self):
        return self.nombre

    class Meta:
        db_table = 'Plataforma'
"""

files['juego.py'] = """from django.db import models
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
"""

files['equipo.py'] = """from django.db import models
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
"""

files['trofeo.py'] = """from django.db import models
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
"""

files['usuario.py'] = """from django.db import models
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
"""

files['consola.py'] = """from django.db import models

class Consola(models.Model):
    codigo_unico = models.CharField(max_length=50, unique=True)
    numero_serie = models.CharField(max_length=100, unique=True)
    nombre = models.CharField(max_length=100)
    cantidad = models.IntegerField(default=1)
    ip_address = models.CharField(max_length=15, null=True, blank=True)
    mac_utp = models.CharField(max_length=17, null=True, blank=True)
    mac_wifi = models.CharField(max_length=17, null=True, blank=True)
    total_controles = models.IntegerField(default=0)

    def registrar_entrada(self):
        self.cantidad += 1
        self.save()

    def registrar_salida(self):
        if self.cantidad > 0:
            self.cantidad -= 1
            self.save()
        else:
            raise ValueError("No hay consolas disponibles")

    def __str__(self):
        return self.nombre

    class Meta:
        db_table = 'Consola'
"""

files['control.py'] = """from django.db import models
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
"""

files['sesion.py'] = """from django.db import models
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
"""

files['__init__.py'] = """from .plataforma import Plataforma
from .juego import Juego
from .equipo import Equipo
from .trofeo import Trofeo
from .usuario import Usuario
from .consola import Consola
from .control import ControlUnidad
from .sesion import SesionEntrenamiento
"""

for k, v in files.items():
    with open(f"api/models/{k}", "w", encoding='utf-8') as f:
        f.write(v)
