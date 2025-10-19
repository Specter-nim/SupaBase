from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    # Apps principales
    path('ecommerce/', include('ecommerce.urls')),
    path('fraude/', include('fraude.urls')),
    path('login-facial/', include('login_facial.urls')),
    path('datos/', include('datos.urls')),
    # Nuevas apps separadas
    path('login_ecomerce/', include('login_ecomerce.urls')),
    path('productos/', include('productos.urls')),
    path('pago/', include('pago.urls')),
]