from django.contrib import admin
from .models import Profile


@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    """Configuracion de visualizacion de perfiles y roles en el Django Admin."""
    list_display = ('user', 'role', 'cedula')
    list_filter = ('role',)
    search_fields = ('user__username', 'cedula')