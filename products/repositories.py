from .models import Product


class ProductRepository:
    """
    Capa de acceso a datos. Las vistas y servicios nunca
    consultan el ORM directamente, solo a través de aquí.
    Esto facilita testear y, si algún día cambian de ORM o
    fuente de datos, solo se modifica este archivo.
    """

    def get_all(self):
        return Product.objects.all()

    def get_by_id(self, product_id: int):
        return Product.objects.filter(id=product_id).first()

    def search(self, query: str):
        return Product.objects.filter(name__icontains=query)

    def filter_by_category(self, category: str):
        return Product.objects.filter(category__iexact=category)

    def create(self, validated_data: dict) -> Product:
        return Product.objects.create(**validated_data)

    def update(self, product: Product, validated_data: dict) -> Product:
        for attr, value in validated_data.items():
            setattr(product, attr, value)
        product.save()
        return product

    def delete(self, product: Product) -> None:
        product.delete()

    def decrease_stock(self, product: Product, quantity: int) -> Product:
        product.stock = max(0, product.stock - quantity)
        product.save()
        return product
