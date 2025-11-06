# django_client/catalog/services.py
import requests
from django.conf import settings

API = settings.API_BASE

def products_all():
    r = requests.get(f'{API}/products', timeout=5)
    if r.status_code == 200:
        return r.json()
    return []

def product_get(pid: int):
    r = requests.get(f'{API}/products/{pid}', timeout=5)
    return r.json() if r.status_code == 200 else None

def product_create(data: dict) -> bool:
    r = requests.post(f'{API}/products', json=data, timeout=5)
    return 200 <= r.status_code < 300

def product_update(pid: int, data: dict) -> bool:
    r = requests.put(f'{API}/products/{pid}', json=data, timeout=5)
    return 200 <= r.status_code < 300

def product_delete(pid: int) -> bool:
    r = requests.delete(f'{API}/products/{pid}', timeout=5)
    return 200 <= r.status_code < 300
