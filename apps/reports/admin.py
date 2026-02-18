from django.contrib import admin
from .models import Report


@admin.register(Report)
class ReportAdmin(admin.ModelAdmin):
    list_display = ('name', 'connection', 'output_format', 'is_active', 'created_at')
    list_filter = ('is_active', 'output_format', 'created_at')
    search_fields = ('name', 'sql_query')
    readonly_fields = ('created_at', 'updated_at')
