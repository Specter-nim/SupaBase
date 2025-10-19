from django.urls import path
from .views import LimpiezaDatos

urlpatterns = [
    path("limpiar/", LimpiezaDatos.as_view(), name="limpieza_datos"),
]