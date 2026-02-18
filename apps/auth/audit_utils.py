"""Funções auxiliares para auditoria e logging."""
from django.conf import settings


def get_client_ip(request):
    """Obtém o IP real do cliente da request."""
    x_forwarded_for = request.META.get('HTTP_X_FORWARDED_FOR')
    if x_forwarded_for:
        ip = x_forwarded_for.split(',')[0]
    else:
        ip = request.META.get('REMOTE_ADDR')
    return ip


def get_user_agent(request):
    """Obtém o User Agent do navegador."""
    return request.META.get('HTTP_USER_AGENT', 'Desconhecido')


def log_audit_action(request, action, description, target_user=None, changes=None):
    """
    Registra uma ação de auditoria com informações da request.
    
    Args:
        request: A request do Django
        action: O tipo de ação (deve estar em AuditLog.ACTION_CHOICES)
        description: Descrição detalhada da ação
        target_user: Usuário afetado pela ação (opcional)
        changes: Dicionário com mudanças (opcional)
    """
    from .models import AuditLog
    
    return AuditLog.log_action(
        user=request.user if request.user.is_authenticated else None,
        action=action,
        description=description,
        target_user=target_user,
        ip_address=get_client_ip(request),
        user_agent=get_user_agent(request),
        changes=changes
    )
