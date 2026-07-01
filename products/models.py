from django.db import models


class Product(models.Model):
    """
    Espejo exacto de Product.kt:
    data class Product(id, name, price, description, imageUrl, category)
    """
    name = models.CharField(max_length=150)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    description = models.TextField(blank=True)
    image_url = models.URLField(blank=True, default="")
    category = models.CharField(max_length=80, blank=True, default="")

    # Campo interno de control de inventario.
    # No forma parte de Product.kt, por eso NO se expone en el serializer.
    stock = models.PositiveIntegerField(default=0)

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return self.name
