from rest_framework import serializers
from .models import Product


class ProductSerializer(serializers.ModelSerializer):
    """
    El JSON de salida coincide 1 a 1 con Product.kt:
    { id, name, price, description, imageUrl, category }

    'stock' es de uso interno del backend y NO se incluye aquí,
    para no romper el parseo de Product.kt en el cliente.
    """
    imageUrl = serializers.URLField(source='image_url', required=False, default="")

    class Meta:
        model = Product
        fields = ['id', 'name', 'price', 'description', 'imageUrl', 'category']
