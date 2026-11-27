from django.apps import AppConfig


class AccountsConfig(AppConfig):
    """Configuracion de la aplicacion de cuentas y registro de senales."""
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'accounts'

    def ready(self):
        # Importa las senales al inicializar la aplicacion
        import accounts.signals