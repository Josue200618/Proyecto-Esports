from django.db import models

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
