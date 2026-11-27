from django.db.models.signals import post_save
from django.contrib.auth.models import User, Group
from django.dispatch import receiver
from .models import Profile


@receiver(post_save, sender=User)
def create_user_profile(sender, instance, created, **kwargs):
    """Senal automatica que crea el perfil y asigna el grupo por defecto al registrar un usuario."""
    if created:
        Profile.objects.create(user=instance)
        default_group, _ = Group.objects.get_or_create(name='Usuario')
        instance.groups.add(default_group)