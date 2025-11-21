from django.shortcuts import render
from .models import Mascotas
from .serializers import MascotaSerializer
from rest_framework.generics import ListCreateAPIView

class MascotasCreateView(ListCreateAPIView):
    queryset = Mascotas.objects.all()
    serializer_class = MascotaSerializer