from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.contrib import messages
from django.views.decorators.http import require_http_methods
from django.http import HttpResponseForbidden, HttpResponse
from django.db.models import Q
from django.utils import timezone
from datetime import datetime, timedelta
from .forms import LoginForm, UserForm, UserManagementForm, UserCreateManagementForm, PasswordResetForm
from .models import UserProfile, Role, Permission, AuditLog
from .audit_utils import log_audit_action
import json


def admin_or_ti_required(view_func):
    """Decorador para verificar se o usuário é ADMIN ou TI."""
    def wrapped_view(request, *args, **kwargs):
        if not request.user.is_authenticated:
            return redirect('auth:login')
        
        if hasattr(request.user, 'profile') and request.user.profile.role.name in ['ADMIN', 'TI']:
            return view_func(request, *args, **kwargs)
        
        return HttpResponseForbidden('Você não tem permissão para acessar esta página.')
    
    return wrapped_view


@require_http_methods(["GET", "POST"])
def login_view(request):
    """View de login."""
    if request.user.is_authenticated:
        return redirect('core:dashboard')
    
    if request.method == 'POST':
        form = LoginForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data['username']
            password = form.cleaned_data['password']
            user = authenticate(request, username=username, password=password)
            
            if user is not None:
                login(request, user)
                # Registrar login no audit log
                log_audit_action(
                    request,
                    action='login',
                    description=f'Usuário "{username}" realizou login no sistema'
                )
                messages.success(request, f'Bem-vindo, {user.username}!')
                return redirect('core:dashboard')
            else:
                # Registrar tentativa de login falha
                AuditLog.log_action(
                    user=None,
                    action='login',
                    description=f'Tentativa de login falha para usuário "{username}"',
                    ip_address=request.META.get('REMOTE_ADDR'),
                    user_agent=request.META.get('HTTP_USER_AGENT', '')
                )
                messages.error(request, 'Usuário ou senha inválidos')
    else:
        form = LoginForm()
    
    return render(request, 'auth/login.html', {'form': form})


@login_required(login_url='auth:login')
def logout_view(request):
    """View de logout."""
    username = request.user.username
    # Registrar logout antes de fazer logout
    log_audit_action(
        request,
        action='logout',
        description=f'Usuário "{username}" realizou logout do sistema'
    )
    logout(request)
    messages.success(request, 'Você saiu com sucesso')
    return redirect('auth:login')


@admin_or_ti_required
def users_list(request):
    """Lista todos os usuários cadastrados."""
    users = User.objects.select_related('profile__role').prefetch_related('profile__permissions').order_by('-date_joined')
    context = {
        'users': users,
        'page_title': 'Gerenciamento de Usuários',
    }
    return render(request, 'auth/users_list.html', context)


@admin_or_ti_required
def user_create(request):
    """Criar novo usuário."""
    if request.method == 'POST':
        form = UserCreateManagementForm(request.POST)
        if form.is_valid():
            # Criar o usuário
            user = User.objects.create_user(
                username=form.cleaned_data['username'],
                email=form.cleaned_data.get('email', ''),
                first_name=form.cleaned_data.get('first_name', ''),
                last_name=form.cleaned_data.get('last_name', ''),
                password=form.cleaned_data['password'],
                is_active=True
            )
            
            # Criar o perfil
            role = form.cleaned_data['role']
            profile = UserProfile.objects.create(user=user, role=role)
            
            # Atribuir permissões
            permissions = form.cleaned_data.get('permissions', [])
            profile.permissions.set(permissions)
            
            # Registrar criação no audit log
            perm_names = ', '.join([p.name for p in permissions]) if permissions else 'Nenhuma'
            log_audit_action(
                request,
                action='user_create',
                description=f'Novo usuário "{user.username}" criado com role "{role.name}" e permissões: {perm_names}',
                target_user=user,
                changes={
                    'username': user.username,
                    'email': user.email,
                    'first_name': user.first_name,
                    'last_name': user.last_name,
                    'role': role.name,
                    'permissions': perm_names
                }
            )
            
            messages.success(request, f'Usuário "{user.username}" criado com sucesso!')
            return redirect('auth:users_list')
    else:
        form = UserCreateManagementForm()
    
    context = {
        'form': form,
        'page_title': 'Criar Novo Usuário',
        'action': 'create'
    }
    return render(request, 'auth/user_form.html', context)


@admin_or_ti_required
def user_edit(request, user_id):
    """Editar usuário existente."""
    user = get_object_or_404(User, pk=user_id)
    
    if request.method == 'POST':
        form = UserManagementForm(request.POST, instance=user)
        if form.is_valid():
            # Guardar valores antigos para registrar mudanças
            old_data = {
                'email': user.email,
                'first_name': user.first_name,
                'last_name': user.last_name,
                'is_active': user.is_active,
                'role': user.profile.role.name if user.profile.role else None,
                'permissions': ', '.join([p.name for p in user.profile.permissions.all()])
            }
            
            form.save()
            
            # Registrar mudanças no audit log
            new_data = {
                'email': user.email,
                'first_name': user.first_name,
                'last_name': user.last_name,
                'is_active': user.is_active,
                'role': user.profile.role.name if user.profile.role else None,
                'permissions': ', '.join([p.name for p in user.profile.permissions.all()])
            }
            
            changes = {}
            for key in old_data:
                if old_data[key] != new_data[key]:
                    changes[key] = {'old': str(old_data[key]), 'new': str(new_data[key])}
            
            if changes:
                log_audit_action(
                    request,
                    action='user_edit',
                    description=f'Usuário "{user.username}" foi editado com as seguintes mudanças: {", ".join(changes.keys())}',
                    target_user=user,
                    changes=changes
                )
            
            messages.success(request, f'Usuário "{user.username}" atualizado com sucesso!')
            return redirect('auth:users_list')
    else:
        form = UserManagementForm(instance=user)
    
    context = {
        'form': form,
        'user': user,
        'page_title': f'Editar Usuário: {user.username}',
        'action': 'edit'
    }
    return render(request, 'auth/user_form.html', context)


@admin_or_ti_required
def user_delete(request, user_id):
    """Deletar usuário."""
    user = get_object_or_404(User, pk=user_id)
    
    if request.method == 'POST':
        username = user.username
        email = user.email
        role = user.profile.role.name if user.profile.role else 'Sem role'
        
        # Registrar deleção no audit log ANTES de deletar
        log_audit_action(
            request,
            action='user_delete',
            description=f'Usuário "{username}" (email: {email}, role: {role}) foi deletado do sistema',
            target_user=user,
            changes={'username': username, 'email': email, 'role': role}
        )
        
        user.delete()
        messages.success(request, f'Usuário "{username}" deletado com sucesso!')
        return redirect('auth:users_list')
    
    context = {
        'user': user,
        'page_title': f'Deletar Usuário: {user.username}'
    }
    return render(request, 'auth/user_confirm_delete.html', context)


@admin_or_ti_required
def user_reset_password(request, user_id):
    """Resetar ou alterar a senha de um usuário.
    
    Apenas users com role 'ADMIN' ou 'TI' podem resetar a senha de outros usuários.
    """
    user = get_object_or_404(User, pk=user_id)
    
    if request.method == 'POST':
        form = PasswordResetForm(request.POST)
        if form.is_valid():
            new_password = form.cleaned_data['new_password']
            user.set_password(new_password)
            user.save()
            
            # Registrar reset de senha no audit log
            log_audit_action(
                request,
                action='user_password_reset',
                description=f'Senha do usuário "{user.username}" foi resetada',
                target_user=user
            )
            
            messages.success(
                request, 
                f'Senha do usuário "{user.username}" alterada com sucesso!'
            )
            return redirect('auth:users_list')
    else:
        form = PasswordResetForm()
    
    context = {
        'form': form,
        'user': user,
        'page_title': f'Alterar Senha: {user.username}',
        'action': 'reset_password'
    }
    return render(request, 'auth/user_reset_password.html', context)


@admin_or_ti_required
def audit_logs(request):
    """Visualizar logs de auditoria do sistema."""
    # Obter filtros da query string
    action_filter = request.GET.get('action', '')
    date_start = request.GET.get('date_start', '')
    date_end = request.GET.get('date_end', '')
    search_query = request.GET.get('search', '')
    
    # Base queryset
    logs = AuditLog.objects.select_related('user', 'target_user').order_by('-timestamp')
    
    # Aplicar filtros
    if action_filter:
        logs = logs.filter(action=action_filter)
    
    # Filtro por intervalo de datas
    if date_start:
        try:
            start_date = datetime.strptime(date_start, '%Y-%m-%d')
            start_date = timezone.make_aware(start_date)
            logs = logs.filter(timestamp__gte=start_date)
        except ValueError:
            pass
    
    if date_end:
        try:
            end_date = datetime.strptime(date_end, '%Y-%m-%d')
            # Adicionar 1 dia para incluir todo o dia final
            end_date = end_date + timedelta(days=1)
            end_date = timezone.make_aware(end_date)
            logs = logs.filter(timestamp__lt=end_date)
        except ValueError:
            pass
    
    if search_query:
        logs = logs.filter(description__icontains=search_query)
    
    # Paginação
    from django.core.paginator import Paginator
    paginator = Paginator(logs, 50)
    page_number = request.GET.get('page', 1)
    page_obj = paginator.get_page(page_number)
    
    # Obter lista de ações únicas para filtro
    actions = AuditLog.objects.values_list('action', flat=True).distinct().order_by('action')
    
    context = {
        'page_obj': page_obj,
        'actions': actions,
        'action_choices': AuditLog._meta.get_field('action').choices,
        'current_action_filter': action_filter,
        'current_date_start': date_start,
        'current_date_end': date_end,
        'current_search': search_query,
        'page_title': 'Log de Auditoria do Sistema',
    }
    
    return render(request, 'auth/audit_logs.html', context)


@admin_or_ti_required
def export_audit_logs(request):
    """Exportar logs de auditoria para arquivo .txt."""
    # Obter filtros (mesmo filtro que na view audit_logs)
    action_filter = request.GET.get('action', '')
    date_start = request.GET.get('date_start', '')
    date_end = request.GET.get('date_end', '')
    search_query = request.GET.get('search', '')
    
    # Base queryset
    logs = AuditLog.objects.select_related('user', 'target_user').order_by('-timestamp')
    
    # Aplicar filtros
    if action_filter:
        logs = logs.filter(action=action_filter)
    
    # Filtro por intervalo de datas
    if date_start:
        try:
            start_date = datetime.strptime(date_start, '%Y-%m-%d')
            start_date = timezone.make_aware(start_date)
            logs = logs.filter(timestamp__gte=start_date)
        except ValueError:
            pass
    
    if date_end:
        try:
            end_date = datetime.strptime(date_end, '%Y-%m-%d')
            # Adicionar 1 dia para incluir todo o dia final
            end_date = end_date + timedelta(days=1)
            end_date = timezone.make_aware(end_date)
            logs = logs.filter(timestamp__lt=end_date)
        except ValueError:
            pass
    
    if search_query:
        logs = logs.filter(description__icontains=search_query)
    
    # Gerar conteúdo do arquivo
    lines = []
    lines.append("=" * 100)
    lines.append("LOG DE AUDITORIA DO SISTEMA - RELATÓRIO EXPORTADO")
    lines.append("=" * 100)
    lines.append(f"Data e Hora da Exportação: {datetime.now().strftime('%d/%m/%Y %H:%M:%S')}")
    lines.append(f"Exportado por: {request.user.username}")
    lines.append("=" * 100)
    lines.append("")
    
    if not logs.exists():
        lines.append("Nenhum registro encontrado com os filtros aplicados.")
    else:
        lines.append(f"Total de Registros: {logs.count()}")
        lines.append("")
        lines.append("-" * 100)
        
        for log in logs:
            lines.append("")
            lines.append(f"ID: {log.id}")
            lines.append(f"Data/Hora: {log.timestamp.strftime('%d/%m/%Y %H:%M:%S')}")
            lines.append(f"Usuário que Executou: {log.user.username if log.user else 'Sistema'}")
            lines.append(f"Tipo de Ação: {log.get_action_display()}")
            
            if log.target_user:
                lines.append(f"Usuário Afetado: {log.target_user.username}")
            
            if log.ip_address:
                lines.append(f"Endereço IP: {log.ip_address}")
            
            if log.user_agent:
                lines.append(f"User Agent: {log.user_agent}")
            
            lines.append(f"Descrição: {log.description}")
            
            if log.changes:
                lines.append("Mudanças Realizadas:")
                for key, value in log.changes.items():
                    if isinstance(value, dict) and 'old' in value and 'new' in value:
                        lines.append(f"  • {key}: '{value['old']}' → '{value['new']}'")
                    else:
                        lines.append(f"  • {key}: {value}")
            
            lines.append("-" * 100)
    
    lines.append("")
    lines.append("=" * 100)
    lines.append("FIM DO RELATÓRIO")
    lines.append("=" * 100)
    
    # Criar resposta HTTP
    content = "\n".join(lines)
    filename = f"auditoria_{datetime.now().strftime('%d%m%Y_%H%M%S')}.txt"
    
    response = HttpResponse(content, content_type='text/plain; charset=utf-8')
    response['Content-Disposition'] = f'attachment; filename="{filename}"'
    
    return response
