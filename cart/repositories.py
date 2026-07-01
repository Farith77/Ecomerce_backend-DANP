from .models import CartItem


class CartRepository:
    def get_items_for_user(self, user):
        return CartItem.objects.filter(user=user).select_related('product')

    def get_item(self, user, product_id: int):
        return CartItem.objects.filter(user=user, product_id=product_id).first()

    def add_or_update(self, user, product, quantity: int) -> CartItem:
        item, created = CartItem.objects.get_or_create(
            user=user, product=product, defaults={'quantity': quantity}
        )
        if not created:
            item.quantity += quantity
            item.save()
        return item

    def remove(self, item: CartItem) -> None:
        item.delete()

    def clear(self, user) -> None:
        CartItem.objects.filter(user=user).delete()
