from django.contrib import admin
from .models import Connection


@admin.register(Connection)
class ConnectionAdmin(admin.ModelAdmin):
    list_display = ('name', 'db_type', 'host', 'database', 'created_at')
    list_filter = ('db_type', 'created_at')
    search_fields = ('name', 'database', 'host')
    readonly_fields = ('created_at', 'updated_at')
