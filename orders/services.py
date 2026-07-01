from cart.repositories import CartRepository
from products.repositories import ProductRepository
from .repositories import OrderRepository

FREE_DELIVERY_THRESHOLD = 500.0
DELIVERY_COST = 15.0


class OrderService:
    """
    Orquesta el flujo de checkout: lee el carrito, crea el pedido,
    descuenta stock y limpia el carrito. Equivale a la lógica que
    tenías en CheckoutScreen, pero ahora vive en el backend.
    """

    def __init__(self, order_repo=None, cart_repo=None, product_repo=None):
        self.order_repo = order_repo or OrderRepository()
        self.cart_repo = cart_repo or CartRepository()
        self.product_repo = product_repo or ProductRepository()

    def checkout(self, user):
        items = self.cart_repo.get_items_for_user(user)
        if not items:
            raise ValueError("El carrito está vacío")

        subtotal = sum(item.product.price * item.quantity for item in items)
        delivery_cost = 0 if subtotal > FREE_DELIVERY_THRESHOLD else DELIVERY_COST
        total = subtotal + delivery_cost

        order = self.order_repo.create(user, total, delivery_cost)

        for item in items:
            self.order_repo.add_item(order, item.product, item.quantity)
            self.product_repo.decrease_stock(item.product, item.quantity)

        self.cart_repo.clear(user)
        return order
