from rest_framework import generics, filters
from rest_framework.permissions import IsAuthenticatedOrReadOnly

from .models import Product
from .serializers import ProductSerializer
from .services import ProductService


class ProductListCreateView(generics.ListCreateAPIView):
    """
    GET  /api/products/        -> lista (con ?search= y ?category=)
    POST /api/products/        -> crea (requiere autenticación)
    """
    serializer_class = ProductSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]
    filter_backends = [filters.SearchFilter]
    search_fields = ['name', 'category']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.service = ProductService()

    def get_queryset(self):
        search = self.request.query_params.get('search')
        category = self.request.query_params.get('category')
        return self.service.list_products(search=search, category=category)


class ProductDetailView(generics.RetrieveUpdateDestroyAPIView):
    """
    GET    /api/products/<id>/  -> detalle
    PUT    /api/products/<id>/  -> actualiza
    DELETE /api/products/<id>/  -> elimina
    """
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]
