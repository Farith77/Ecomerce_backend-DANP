from django.contrib.auth import authenticate
from rest_framework import serializers
from .models import User


class UserSerializer(serializers.ModelSerializer):
    """
    Salida idéntica a User.kt:
    { id, name, username, email, profileImageUrl }

    'password' nunca se devuelve en este serializer por seguridad,
    aunque exista en el modelo de Kotlin para uso en formularios locales.
    """
    profileImageUrl = serializers.URLField(source='profile_image_url', required=False, default="")

    class Meta:
        model = User
        fields = ['id', 'name', 'username', 'email', 'profileImageUrl']


class RegisterSerializer(serializers.ModelSerializer):
    """
    Entrada esperada desde Android al registrarse, igual a User.kt:
    { name, username, email, password, profileImageUrl }
    """
    password = serializers.CharField(write_only=True, min_length=6)
    profileImageUrl = serializers.URLField(source='profile_image_url', required=False, default="", allow_blank=True)

    class Meta:
        model = User
        fields = ['id', 'name', 'username', 'email', 'password', 'profileImageUrl']

    def create(self, validated_data):
        password = validated_data.pop('password')
        user = User(**validated_data)
        user.set_password(password)
        user.save()
        return user


class LoginSerializer(serializers.Serializer):
    username = serializers.CharField()
    password = serializers.CharField(write_only=True)

    def validate(self, data):
        user = authenticate(username=data['username'], password=data['password'])
        if not user:
            raise serializers.ValidationError("Credenciales inválidas")
        data['user'] = user
        return data
