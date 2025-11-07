from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from catalog.views import landing, home, signup_view, admin_dashboard
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

urlpatterns = [
    # Portada pública con logo + registro
    path('', landing, name='landing'),

    # Web (home de tienda)
    path('api/v1/home/', home, name='home'),

    # Auth web (usa vistas builtin de Django)
    path('accounts/', include('django.contrib.auth.urls')),       # /accounts/login/  /accounts/logout/
    path('accounts/signup/', signup_view, name='signup'),         # registro

    # Dashboard solo para admin
    path('dashboard/', admin_dashboard, name='admin_dashboard'),

    # Admin de Django
    path('admin/', admin.site.urls),

    # API v1 (DRF, sin cambios)
    path('api/v1/', include('catalog.urls')),

    # JWT para clientes externos (ASP.NET / PHP)
    path('api/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
]

# Servir media (solo dev)
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
