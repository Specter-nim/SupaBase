from django.urls import path
from .views import SimulacionPago

urlpatterns = [
    path("", SimulacionPago.as_view(), name="pago"),
]