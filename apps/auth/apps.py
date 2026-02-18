from django.apps import AppConfig


class AuthConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'apps.auth'
    label = 'user_auth'  # Label customizado para evitar conflito com django.contrib.auth    
    def ready(self):
        """Registra os signals ao carregar a app."""
        import apps.auth.signals  # noqa