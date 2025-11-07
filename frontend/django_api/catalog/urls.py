from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import CategoryViewSet, ProductViewSet, CartViewSet, home, add_to_cart_page, cart_page

router = DefaultRouter()
router.register('categories', CategoryViewSet, basename='category')
router.register('products', ProductViewSet, basename='product')
router.register('cart',     CartViewSet,    basename='cart')

urlpatterns = [
    path('', include(router.urls)),      # /api/v1/...
    path('home/', home, name='home'),
    # Web carrito (sesión Django)
    path('shop/add/<int:product_id>/', add_to_cart_page, name='add_to_cart_page'),
    path('shop/cart/', cart_page, name='cart_page'),
]
