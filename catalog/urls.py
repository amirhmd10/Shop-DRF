from rest_framework.routers import DefaultRouter
from .views import CategoryViewSet, BrandViewSet, ProductViewSet, ProductImageViewSet, ProductSearchViewSet

router = DefaultRouter()
router.register('categories', CategoryViewSet)
router.register('brands', BrandViewSet)
router.register('products', ProductViewSet)
router.register('images', ProductImageViewSet)
router.register('search', ProductSearchViewSet)
urlpatterns = router.urls
