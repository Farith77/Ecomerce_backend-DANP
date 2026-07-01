from products.repositories import ProductRepository
from .repositories import CartRepository


class CartService:
    def __init__(self, cart_repo: CartRepository = None, product_repo: ProductRepository = None):
        self.cart_repo = cart_repo or CartRepository()
        self.product_repo = product_repo or ProductRepository()

    def get_cart(self, user):
        return self.cart_repo.get_items_for_user(user)

    def add_item(self, user, product_id: int, quantity: int):
        product = self.product_repo.get_by_id(product_id)
        if not product:
            raise ValueError("Producto no encontrado")
        if product.stock < quantity:
            raise ValueError("Stock insuficiente")
        return self.cart_repo.add_or_update(user, product, quantity)

    def remove_item(self, user, product_id: int):
        item = self.cart_repo.get_item(user, product_id)
        if item:
            self.cart_repo.remove(item)

    def get_total(self, user) -> float:
        items = self.get_cart(user)
        return sum(item.product.price * item.quantity for item in items)
