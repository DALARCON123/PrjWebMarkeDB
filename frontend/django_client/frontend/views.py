from django.shortcuts import render, redirect
from django.core.paginator import Paginator
from django.conf import settings
from django.contrib import messages
import requests

API = settings.FLASK_API_BASE.rstrip("/")

def _api_get_products():
    r = requests.get(f"{API}/products", timeout=8)
    r.raise_for_status()
    return r.json()

def _api_get_product(pid):
    r = requests.get(f"{API}/products/{pid}", timeout=8)
    r.raise_for_status()
    return r.json()

def _api_create_product(payload):
    r = requests.post(f"{API}/products", json=payload, timeout=10)
    return r

def _api_update_product(pid, payload):
    r = requests.put(f"{API}/products/{pid}", json=payload, timeout=10)
    return r

def _api_delete_product(pid):
    r = requests.delete(f"{API}/products/{pid}", timeout=10)
    return r

# ======== Páginas ========

def vitrine(request):
    """Listado con búsqueda (q) y paginación (10 por página)."""
    q = (request.GET.get("q") or "").strip().lower()
    page = request.GET.get("page") or 1
    items, error = [], None

    try:
        items = _api_get_products()
        if q:
            items = [p for p in items if q in f"{p.get('name','')} {p.get('description','')}".lower()]
    except Exception as exc:
        error = f"Impossible de charger les produits : {exc}"

    paginator = Paginator(items, 10)
    page_obj = paginator.get_page(page)

    return render(request, "frontend/products_list.htm", {
        "q": q,
        "products": page_obj.object_list,
        "page_obj": page_obj,
        "error": error,
    })

def product_create(request):
    if request.method == "POST":
        payload = {
            "name": request.POST.get("name", "").strip(),
            "description": request.POST.get("description", "").strip(),
            "price": request.POST.get("price", "0").strip(),
            "picture": request.POST.get("picture", "").strip(),
        }
        try:
            resp = _api_create_product(payload)
            if resp.ok:
                messages.success(request, "Produit créé avec succès.")
                return redirect("frontend:products")
            else:
                messages.error(request, f"Erreur API : {resp.status_code} – {resp.text}")
        except Exception as exc:
            messages.error(request, f"Erreur réseau : {exc}")

    return render(request, "frontend/product_form.htm", {"mode": "create", "product": {}})

def product_edit(request, pid: int):
    product, error = None, None
    try:
        product = _api_get_product(pid)
    except Exception as exc:
        error = f"Erreur : {exc}"
    if request.method == "POST":
        payload = {
            "name": request.POST.get("name", "").strip(),
            "description": request.POST.get("description", "").strip(),
            "price": request.POST.get("price", "0").strip(),
            "picture": request.POST.get("picture", "").strip(),
        }
        try:
            resp = _api_update_product(pid, payload)
            if resp.ok:
                messages.success(request, "Produit mis à jour.")
                return redirect("frontend:products")
            else:
                messages.error(request, f"Erreur API : {resp.status_code} – {resp.text}")
        except Exception as exc:
            messages.error(request, f"Erreur réseau : {exc}")

    return render(request, "frontend/product_form.htm", {"mode": "edit", "product": product, "error": error})

def product_delete(request, pid: int):
    product = None
    try:
        product = _api_get_product(pid)
    except Exception:
        pass

    if request.method == "POST":
        try:
            resp = _api_delete_product(pid)
            if resp.ok or resp.status_code == 204:
                messages.success(request, "Produit supprimé.")
                return redirect("frontend:products")
            else:
                messages.error(request, f"Erreur API : {resp.status_code} – {resp.text}")
        except Exception as exc:
            messages.error(request, f"Erreur réseau : {exc}")

    return render(request, "frontend/confirm_delete.htm", {"product": product})

def offres(request):
    return render(request, "frontend/placeholder.htm", {"title": "Offres"})

def support(request):
    return render(request, "frontend/placeholder.htm", {"title": "Support"})
