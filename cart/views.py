from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from .serializers import CartItemSerializer
from .services import CartService


class CartView(APIView):
    """
    GET    /api/cart/        -> lista los ítems del carrito del usuario autenticado
    POST   /api/cart/        -> agrega un producto {product_id, quantity}
    DELETE /api/cart/<id>/   -> elimina un producto (product_id en la URL)
    """
    permission_classes = [IsAuthenticated]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.service = CartService()

    def get(self, request):
        items = self.service.get_cart(request.user)
        serializer = CartItemSerializer(items, many=True)
        return Response({
            "items": serializer.data,
            "total": self.service.get_total(request.user),
        })

    def post(self, request):
        product_id = request.data.get('product_id')
        quantity = int(request.data.get('quantity', 1))
        try:
            item = self.service.add_item(request.user, product_id, quantity)
        except ValueError as e:
            return Response({"detail": str(e)}, status=status.HTTP_400_BAD_REQUEST)
        return Response(CartItemSerializer(item).data, status=status.HTTP_201_CREATED)

    def delete(self, request, product_id):
        self.service.remove_item(request.user, product_id)
        return Response(status=status.HTTP_204_NO_CONTENT)
