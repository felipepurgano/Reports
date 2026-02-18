from django.contrib import admin
from .models import Role, UserProfile, AuditLog


@admin.register(Role)
class RoleAdmin(admin.ModelAdmin):
    list_display = ('name',)
    search_fields = ('name',)


@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'role')
    search_fields = ('user__username', 'role__name')
    list_filter = ('role',)


@admin.register(AuditLog)
class AuditLogAdmin(admin.ModelAdmin):
    list_display = ('id', 'timestamp', 'user', 'action', 'target_user', 'ip_address')
    search_fields = ('description', 'user__username', 'target_user__username')
    list_filter = ('action', 'timestamp', 'user')
    readonly_fields = ('timestamp', 'user', 'action', 'description', 'ip_address', 'user_agent', 'target_user', 'changes')
    date_hierarchy = 'timestamp'
    
    def has_add_permission(self, request):
        """Impedir adição manual de logs via admin."""
        return False
    
    def has_delete_permission(self, request, obj=None):
        """Impedir deleção de logs via admin."""
        return False
    
    def has_change_permission(self, request, obj=None):
        """Permitir apenas visualização, não edição."""
        return True
