from django.db.models.signals import post_save, post_delete
from django.dispatch import receiver
from django.contrib.auth.models import User
from .models import AuditLog, UserProfile


@receiver(post_save, sender=User)
def log_user_changes(sender, instance, created, **kwargs):
    """Registra criação ou edição de usuários."""
    # Evitar registrar durante migrações
    if not hasattr(instance, '_audit_skip'):
        pass  # As ações de login/logout e reset de senha são registradas manualmente


@receiver(post_delete, sender=User)
def log_user_deletion(sender, instance, **kwargs):
    """Registra deleção de usuários."""
    pass  # A deleção é registrada manualmente na view
