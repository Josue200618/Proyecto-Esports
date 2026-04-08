from rest_framework import serializers
from api.models import SesionEntrenamiento

class SesionEntrenamientoSerializer(serializers.ModelSerializer):
    class Meta:
        model = SesionEntrenamiento
        fields = '__all__'
