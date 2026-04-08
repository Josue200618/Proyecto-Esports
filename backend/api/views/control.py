from rest_framework import viewsets
from api.models import ControlUnidad
from api.serializers import ControlUnidadSerializer

class ControlUnidadViewSet(viewsets.ModelViewSet):
    queryset = ControlUnidad.objects.all()
    serializer_class = ControlUnidadSerializer
