from .repositories import ProductRepository


class ProductService:
    """
    Capa de lógica de negocio. Las views llaman a este servicio,
    nunca al repositorio directamente. Aquí van las reglas:
    validaciones, cálculos, combinaciones de varios repositorios, etc.
    """

    def __init__(self, repository: ProductRepository = None):
        self.repository = repository or ProductRepository()

    def list_products(self, search: str = None, category: str = None):
        if search:
            return self.repository.search(search)
        if category:
            return self.repository.filter_by_category(category)
        return self.repository.get_all()

    def get_product(self, product_id: int):
        return self.repository.get_by_id(product_id)

    def create_product(self, validated_data: dict):
        return self.repository.create(validated_data)

    def update_product(self, product, validated_data: dict):
        return self.repository.update(product, validated_data)

    def delete_product(self, product) -> None:
        self.repository.delete(product)

    def has_enough_stock(self, product, quantity: int) -> bool:
        return product.stock >= quantity
