from django.contrib import admin
from django.urls import path, include

# Enrutamiento principal del proyecto: panel administrativo, nucleo y cuentas
urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('core.urls')),
    path('accounts/', include('accounts.urls')),
]