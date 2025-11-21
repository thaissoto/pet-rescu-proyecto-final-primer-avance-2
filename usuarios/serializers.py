from rest_framework import serializers
from .models import Usuario

class UsuarioSerializer(serializers.ModelSerializer):
    class Meta:
        model = Usuario
        fields = ["id","first_name","last_name","email","password","username","cedula","direccion","num_telefono"]
        
    def validate(self, data):
        # Verificar correo duplicado
        if Usuario.objects.filter(email=data.get("email")).exists():
            raise serializers.ValidationError({"email": "Este correo ya está registrado."})

        # Verificar cédula duplicada
        if Usuario.objects.filter(cedula=data.get("cedula")).exists():
            raise serializers.ValidationError({"cedula": "Esta cédula ya está registrada."})

        # Verificar número de teléfono duplicado
        if Usuario.objects.filter(num_telefono=data.get("num_telefono")).exists():
            raise serializers.ValidationError({"num_telefono": "Este número de teléfono ya está registrado."})

        return data
    
    def create(self, validated_data):
        clave_cifrada = validated_data.pop("password")
        usuario = Usuario(**validated_data)
        usuario.set_password(clave_cifrada)
        usuario.save()
        return usuario
    
