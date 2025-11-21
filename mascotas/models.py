from django.db import models

# Create your models here.
class Mascotas(models.Model):
    ESTADO_PERROS = (
        ("perdido","PERDIDO"),
        ("adoptado","ADOPTADO"),
        ("paciente","PACIENTE")
    )
    usuario = models.ForeignKey("usuarios.Usuario",on_delete=models.CASCADE)
    raza =  models.CharField(max_length=200)
    descripcion = models.CharField(max_length=200)
    nombre = models.CharField(max_length=200)
    estado_perro = models.CharField(choices=ESTADO_PERROS,max_length=30)
    

   
