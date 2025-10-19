from django.urls import path
from .views import LoginEcommerceSimple

urlpatterns = [
    path("login/", LoginEcommerceSimple.as_view(), name="login_ecomerce"),
]