from rest_framework import generics, status
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import Order
from .serializers import OrderSerializer
from .services import OrderService


class OrderListView(generics.ListAPIView):
    """GET /api/orders/  -> historial de pedidos del usuario"""
    serializer_class = OrderSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Order.objects.filter(user=self.request.user).prefetch_related('items')


class CheckoutView(APIView):
    """POST /api/orders/checkout/  -> confirma el pedido a partir del carrito actual"""
    permission_classes = [IsAuthenticated]

    def post(self, request):
        service = OrderService()
        try:
            order = service.checkout(request.user)
        except ValueError as e:
            return Response({"detail": str(e)}, status=status.HTTP_400_BAD_REQUEST)
        return Response(OrderSerializer(order).data, status=status.HTTP_201_CREATED)
