from django.db import models
from django.contrib.auth.models import AbstractUser

class Usuario(AbstractUser):
    ROL_OPCIONES = (
        ("veterinario","VETERINARIO"),
        ("admin","ADMIN"),
        ("usuario","USUARIO")
    )
    num_telefono = models.CharField(max_length=20, unique=True)
    cedula = models.CharField(max_length=12, unique=True)
    direccion = models.CharField(max_length=200)
    rol = models.CharField(choices=ROL_OPCIONES,max_length=30)
