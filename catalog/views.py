from django_filters.rest_framework import DjangoFilterBackend
from rest_framework import viewsets, permissions, generics , filters
from .models import Category, Brand, Product, ProductImage
from .serializers import CategorySerializer, BrandSerializer, ProductSerializer, ProductImageSerializer, \
    ProductCreateSerializer

from django_filters.rest_framework import DjangoFilterBackend

class CategoryViewSet(viewsets.ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]


class BrandViewSet(viewsets.ModelViewSet):
    queryset = Brand.objects.all()
    serializer_class = BrandSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]


class ProductImageViewSet(viewsets.ModelViewSet):
    queryset = ProductImage.objects.all()
    serializer_class = ProductImageSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

    def perform_create(self, serializer):
        serializer.save()


class ProductViewSet(viewsets.ModelViewSet):
    queryset = Product.objects.select_related('category','brand','seller').prefetch_related('images').all()
    permissions_classes = [permissions.IsAuthenticatedOrReadOnly]

    def get_serializer_class(self):
        if self.action in ['create','update']:
            return ProductCreateSerializer
        return ProductSerializer

    def get_create(self, serializer):
        serializer.save(seller=self.request.user)


class ProductSearchViewSet(generics.ListAPIView):
    queryset = Product.objects.all().select_related('category','brand')
    serializer_class = ProductSerializer
    filter_backends = [filters.SearchFilter , filters.OrderingFilter, DjangoFilterBackend]
    search_fields = ['name','logo','brand__name','category__name']

    filterset_fields ={
        'price' : ['gte','lte'],
        'brand__id':['exact'],
        'category__id':['exact'],
        'stock':['gte','lte'],
    }

    ordering_fields = ['price','created_at']
    ordering = ['-created_at']
