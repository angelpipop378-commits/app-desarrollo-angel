from django.shortcuts import render


def home_view(request):
    """Vista principal que determina el rol del usuario activo para renderizar su panel."""
    role = 'visitante'
    if request.user.is_authenticated:
        if request.user.is_superuser:
            role = 'administrador'
        elif hasattr(request.user, 'profile'):
            role = request.user.profile.role
        else:
            role = 'usuario'
    return render(request, 'home.html', {'role': role})