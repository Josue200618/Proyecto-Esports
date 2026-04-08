from rest_framework import serializers
from api.models import ControlUnidad

class ControlUnidadSerializer(serializers.ModelSerializer):
    class Meta:
        model = ControlUnidad
        fields = '__all__'
