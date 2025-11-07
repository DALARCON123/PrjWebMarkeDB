# --- Django (web) ---
from django.contrib.auth.decorators import login_required, user_passes_test
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth import login

from .forms import SignupForm
from .models import Category, Product, CartItem

# --- DRF (API) ---
from rest_framework import viewsets, permissions, decorators, response, status
from .serializers import CategorySerializer, ProductSerializer, CartItemSerializer

# ---------- VISTAS WEB ----------
def landing(request):
    return render(request, 'catalog/landing.html')

def home(request):
    products = Product.objects.filter(is_active=True).order_by('-created_at')[:12]
    return render(request, 'catalog/home.html', {'products': products})

def signup_view(request):
    if request.method == "POST":
        form = SignupForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, "¡Cuenta creada!")
            return redirect('home')
    else:
        form = SignupForm()
    return render(request, 'catalog/signup.html', {'form': form})

@user_passes_test(lambda u: u.is_staff)
def admin_dashboard(request):
    total_products = Product.objects.count()
    total_cart_items = CartItem.objects.count()
    return render(request, 'catalog/admin_dashboard.html', {
        'total_products': total_products,
        'total_cart_items': total_cart_items,
    })

@login_required
def add_to_cart_page(request, product_id):
    product = get_object_or_404(Product, id=product_id, is_active=True)
    item, created = CartItem.objects.get_or_create(
        user=request.user, product=product, defaults={'qty': 1}
    )
    if not created:
        item.qty += 1
        item.save()
    messages.success(request, f"{product.name} agregado al carrito.")
    return redirect('home')

@login_required
def cart_page(request):
    items = CartItem.objects.filter(user=request.user).select_related('product')
    total = sum(i.line_total for i in items)
    return render(request, 'catalog/cart.html', {'items': items, 'total': total})

# ---------- API DRF ----------
class CategoryViewSet(viewsets.ModelViewSet):
    queryset = Category.objects.all().order_by('name')
    serializer_class = CategorySerializer
    permission_classes = [permissions.AllowAny]

class ProductViewSet(viewsets.ModelViewSet):
    queryset = Product.objects.all().order_by('-created_at')
    serializer_class = ProductSerializer
    permission_classes = [permissions.AllowAny]

class CartViewSet(viewsets.ViewSet):
    permission_classes = [permissions.IsAuthenticated]

    def list(self, request):
        qs = CartItem.objects.filter(user=request.user).select_related('product')
        ser = CartItemSerializer(qs, many=True)
        return response.Response(ser.data)

    @decorators.action(detail=False, methods=['post'])
    def add(self, request):
        pid = request.data.get('product_id')
        qty = int(request.data.get('qty', 1))
        product = get_object_or_404(Product, pk=pid)
        item, created = CartItem.objects.get_or_create(
            user=request.user, product=product, defaults={'qty': qty}
        )
        if not created:
            item.qty += qty
            item.save()
        return response.Response({'ok': True}, status=status.HTTP_200_OK)

    @decorators.action(detail=False, methods=['post'])
    def clear(self, request):
        CartItem.objects.filter(user=request.user).delete()
        return response.Response({'ok': True}, status=status.HTTP_200_OK)
