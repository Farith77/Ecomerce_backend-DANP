from django.conf import settings
from django.db import models
from products.models import Product


class CartItem(models.Model):
    """
    Espejo de CartItem.kt:
    data class CartItem(product: Product, quantity: Int)

    El campo 'user' es de control interno del backend (para saber
    de quién es cada ítem); NO aparece en CartItem.kt y por eso
    no se expone en el serializer.
    """
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='cart_items')
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=1)

    class Meta:
        unique_together = ('user', 'product')

    def __str__(self):
        return f"{self.user.username} - {self.product.name} x{self.quantity}"
