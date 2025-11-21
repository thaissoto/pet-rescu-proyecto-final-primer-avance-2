from rest_framework import serializers
from .models import Mascotas

class MascotaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Mascotas
        fields = "__all__"