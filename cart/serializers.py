from rest_framework import serializers
from products.serializers import ProductSerializer
from .models import CartItem


class CartItemSerializer(serializers.ModelSerializer):
    """
    Salida idéntica a CartItem.kt: { product, quantity }
    'product_id' solo se usa de ENTRADA al hacer POST, no se devuelve.
    """
    product = ProductSerializer(read_only=True)
    product_id = serializers.IntegerField(write_only=True)

    class Meta:
        model = CartItem
        fields = ['product', 'quantity', 'product_id']
