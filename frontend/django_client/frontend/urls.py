from django.urls import path
from . import views

app_name = "frontend"

urlpatterns = [
    path("", views.vitrine, name="home"),                          # Vitrine (inicio) = listado
    path("produits/", views.vitrine, name="products"),
    path("produits/creer/", views.product_create, name="product_create"),
    path("produits/<int:pid>/modifier/", views.product_edit, name="product_edit"),
    path("produits/<int:pid>/supprimer/", views.product_delete, name="product_delete"),

    # Páginas de menú (solo mock, modificables)
    path("offres/", views.offres, name="offers"),
    path("support/", views.support, name="support"),
]
