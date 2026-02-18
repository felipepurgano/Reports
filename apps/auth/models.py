from django.db import models
from django.contrib.auth.models import User


class Role(models.Model):
    """Modelo de roles/papéis de usuário."""
    name = models.CharField(max_length=50, unique=True)
    
    class Meta:
        verbose_name = 'Role'
        verbose_name_plural = 'Roles'
    
    def __str__(self):
        return self.name


class Permission(models.Model):
    """Modelo para controlar permissões granulares do sistema."""
    PERMISSION_CHOICES = [
        ('create_queries', 'Criar e editar SELECTs'),
        ('view_download', 'Visualizar e baixar relatórios'),
        ('manage_extensions', 'Alterar extensões de relatórios'),
        ('manage_connections', 'Gerenciar conexões com banco de dados'),
        ('manage_users', 'Gerenciar usuários e permissões'),
        ('delete_reports', 'Deletar relatórios'),
    ]
    
    code = models.CharField(max_length=50, unique=True, choices=PERMISSION_CHOICES)
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True, null=True)
    
    class Meta:
        verbose_name = 'Permissão'
        verbose_name_plural = 'Permissões'
    
    def __str__(self):
        return self.name


class UserProfile(models.Model):
    """Extensão do modelo User padrão do Django."""
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    role = models.ForeignKey(Role, on_delete=models.SET_NULL, null=True, blank=True, related_name='users')
    permissions = models.ManyToManyField(Permission, blank=True, related_name='users')
    
    class Meta:
        verbose_name = 'Perfil de Usuário'
        verbose_name_plural = 'Perfis de Usuários'
    
    def __str__(self):
        return f"{self.user.username} - {self.role}"
    
    def has_permission(self, permission_code):
        """Verifica se o usuário tem uma permissão específica."""
        return self.permissions.filter(code=permission_code).exists()


class AuditLog(models.Model):
    """Modelo para registrar todas as ações de auditoria no sistema."""
    ACTION_CHOICES = [
        ('login', 'Login'),
        ('logout', 'Logout'),
        ('user_create', 'Criação de Usuário'),
        ('user_edit', 'Edição de Usuário'),
        ('user_delete', 'Deleção de Usuário'),
        ('user_password_reset', 'Reset de Senha'),
        ('connection_create', 'Criação de Conexão'),
        ('connection_edit', 'Edição de Conexão'),
        ('connection_delete', 'Deleção de Conexão'),
        ('report_create', 'Criação de Relatório'),
        ('report_edit', 'Edição de Relatório'),
        ('report_delete', 'Deleção de Relatório'),
        ('report_view', 'Visualização de Relatório'),
        ('report_download', 'Download de Relatório'),
        ('system_access', 'Acesso ao Sistema'),
        ('permission_change', 'Mudança de Permissão'),
    ]
    
    user = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='audit_logs'
    )
    action = models.CharField(max_length=50, choices=ACTION_CHOICES)
    description = models.TextField(help_text='Descrição detalhada da ação')
    ip_address = models.GenericIPAddressField(null=True, blank=True)
    user_agent = models.TextField(blank=True, null=True)
    target_user = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='audit_logs_as_target',
        help_text='Usuário afetado pela ação (se aplicável)'
    )
    timestamp = models.DateTimeField(auto_now_add=True, db_index=True)
    changes = models.JSONField(null=True, blank=True, help_text='Mudanças realizadas em formato JSON')
    
    class Meta:
        verbose_name = 'Log de Auditoria'
        verbose_name_plural = 'Logs de Auditoria'
        ordering = ['-timestamp']
        indexes = [
            models.Index(fields=['-timestamp']),
            models.Index(fields=['user', '-timestamp']),
            models.Index(fields=['action', '-timestamp']),
        ]
    
    def __str__(self):
        return f"{self.get_action_display()} - {self.user} - {self.timestamp.strftime('%d/%m/%Y %H:%M:%S')}"
    
    @classmethod
    def log_action(cls, user, action, description, target_user=None, ip_address=None, user_agent=None, changes=None):
        """
        Método auxiliar para registrar ações de auditoria.
        
        Args:
            user: Usuário que realizou a ação
            action: Tipo de ação (deve estar em ACTION_CHOICES)
            description: Descrição detalhada da ação
            target_user: Usuário afetado pela ação (opcional)
            ip_address: Endereço IP do usuário (opcional)
            user_agent: User agent do navegador (opcional)
            changes: Dicionário com mudanças realizadas (opcional)
        """
        return cls.objects.create(
            user=user,
            action=action,
            description=description,
            target_user=target_user,
            ip_address=ip_address,
            user_agent=user_agent,
            changes=changes
        )
