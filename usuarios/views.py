from django.shortcuts import render
from rest_framework.generics import ListCreateAPIView
from .models import Usuario
from .serializers import UsuarioSerializer
from rest_framework.views import APIView
from django.contrib.auth import authenticate
from rest_framework.response import Response

class UsuarioCreateView(ListCreateAPIView):
    queryset = Usuario.objects.all()
    serializer_class = UsuarioSerializer

class UsuarioLoginView(APIView):
    def post(self,request):
        nombre_usuario = request.data.get("username")
        clave_usuario = request.data.get("password")
        
        usuario = authenticate(username=nombre_usuario,password=clave_usuario)
        
        if usuario is not None:
            return Response({"mensaje":"Inicio de sesión exitoso"})
        else:
            return Response({"mensaje":"Credenciales inválidas"},status=401)
            
