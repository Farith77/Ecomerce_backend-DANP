from .models import Order, OrderItem


class OrderRepository:
    def get_for_user(self, user):
        return Order.objects.filter(user=user).prefetch_related('items')

    def create(self, user, total, delivery_cost) -> Order:
        return Order.objects.create(user=user, total=total, delivery_cost=delivery_cost)

    def add_item(self, order, product, quantity) -> OrderItem:
        return OrderItem.objects.create(
            order=order,
            product=product,
            product_name=product.name,
            unit_price=product.price,
            quantity=quantity,
        )
