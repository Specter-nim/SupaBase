from django.urls import path
from .views import LoginEcommerce, ProductosView, PagoView

urlpatterns = [
    path("login/", LoginEcommerce.as_view(), name="login_ecomerce"),
    path("productos/", ProductosView.as_view(), name="productos"),
    path("pago/", PagoView.as_view(), name="pago"),
]