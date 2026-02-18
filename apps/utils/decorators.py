from functools import wraps
from django.http import HttpResponseForbidden
from django.shortcuts import redirect
from django.urls import reverse


def role_required(*roles):
    """
    Decorador que verifica se o usuário tem uma das roles especificadas.
    
    Exemplo:
    @role_required('ADMIN', 'TI')
    def minha_view(request):
        ...
    """
    def decorator(view_func):
        @wraps(view_func)
        def wrapper(request, *args, **kwargs):
            # Verifica se está autenticado
            if not request.user.is_authenticated:
                return redirect(reverse('auth:login'))
            
            # Tenta obter o perfil do usuário
            try:
                user_role = request.user.profile.role.name if request.user.profile and request.user.profile.role else None
            except Exception:
                user_role = None
            
            # Verifica se a role do usuário está na lista permitida
            if user_role not in roles:
                return HttpResponseForbidden('Você não tem permissão para acessar esta página.')
            
            return view_func(request, *args, **kwargs)
        return wrapper
    return decorator


def permission_required(*permission_codes):
    """
    Decorador que verifica se o usuário tem uma das permissões especificadas.
    
    Exemplo:
    @permission_required('create_queries', 'manage_extensions')
    def minha_view(request):
        ...
    """
    def decorator(view_func):
        @wraps(view_func)
        def wrapper(request, *args, **kwargs):
            # Verifica se está autenticado
            if not request.user.is_authenticated:
                return redirect(reverse('auth:login'))
            
            # Verifica se o usuário tem pelo menos uma das permissões
            if not hasattr(request.user, 'profile'):
                return HttpResponseForbidden('Você não tem permissão para acessar esta página.')
            
            has_permission = False
            for perm_code in permission_codes:
                if request.user.profile.has_permission(perm_code):
                    has_permission = True
                    break
            
            if not has_permission:
                return HttpResponseForbidden('Você não tem permissão para acessar esta página.')
            
            return view_func(request, *args, **kwargs)
        return wrapper
    return decorator
