from django.urls import path
from .views import CatalogoProductos

urlpatterns = [
    path("", CatalogoProductos.as_view(), name="productos"),
]