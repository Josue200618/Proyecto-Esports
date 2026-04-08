from rest_framework import viewsets
from api.models import SesionEntrenamiento
from api.serializers import SesionEntrenamientoSerializer

class SesionEntrenamientoViewSet(viewsets.ModelViewSet):
    queryset = SesionEntrenamiento.objects.all()
    serializer_class = SesionEntrenamientoSerializer
