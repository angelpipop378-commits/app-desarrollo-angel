from django.urls import path
from . import views

# Ruta principal de la aplicacion web
urlpatterns = [
    path('', views.home_view, name='home'),
]