from django.urls import path
from .views import DeteccionFraude

urlpatterns = [
    path("detectar/", DeteccionFraude.as_view(), name="fraude"),
]