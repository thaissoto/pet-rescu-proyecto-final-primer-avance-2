from django.db import models

# Create your models here.
class Cita(models.Model):
    usuario = models.ForeignKey("usuarios.Usuario",on_delete=models.CASCADE)
    fecha_cita = models.DateTimeField()
    medico = models.ForeignKey("usuarios.Usuario",on_delete=models.CASCADE,related_name="doctor")
    