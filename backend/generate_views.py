import os

# Generador de Serializers
files_ser = {}
modelos = ['Plataforma', 'Juego', 'Equipo', 'Trofeo', 'Usuario', 'Consola', 'ControlUnidad', 'SesionEntrenamiento']
archivos = ['plataforma.py', 'juego.py', 'equipo.py', 'trofeo.py', 'usuario.py', 'consola.py', 'control.py', 'sesion.py']

for m, f in zip(modelos, archivos):
    files_ser[f] = f"""from rest_framework import serializers
from api.models import {m}

class {m}Serializer(serializers.ModelSerializer):
    class Meta:
        model = {m}
        fields = '__all__'
"""

files_ser['__init__.py'] = "\n".join([f"from .{f.replace('.py', '')} import {m}Serializer" for m, f in zip(modelos, archivos)])

for k, v in files_ser.items():
    with open(f"api/serializers/{k}", "w", encoding='utf-8') as f:
        f.write(v)

# Generador de Views
files_views = {}
for m, f in zip(modelos, archivos):
    files_views[f] = f"""from rest_framework import viewsets
from api.models import {m}
from api.serializers import {m}Serializer

class {m}ViewSet(viewsets.ModelViewSet):
    queryset = {m}.objects.all()
    serializer_class = {m}Serializer
"""

files_views['__init__.py'] = "\n".join([f"from .{f.replace('.py', '')} import {m}ViewSet" for m, f in zip(modelos, archivos)])

for k, v in files_views.items():
    with open(f"api/views/{k}", "w", encoding='utf-8') as f:
        f.write(v)
