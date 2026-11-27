from django.db import models
from django.contrib.auth.models import User


class Profile(models.Model):
    """Modelo de perfil extendido vinculado 1 a 1 con el usuario de Django."""
    ROLES = (
        ('administrador', 'Administrador'),
        ('gestor', 'Gestor'),
        ('usuario', 'Usuario'),
    )
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    role = models.CharField(max_length=20, choices=ROLES, default='usuario')
    cedula = models.CharField(max_length=20, blank=True, null=True)

    def __str__(self):
        return f"{self.user.username} - {self.get_role_display()}"