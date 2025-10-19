from django.urls import path
from .views import LoginFacial

urlpatterns = [
    path("login/", LoginFacial.as_view(), name="login_facial"),
]