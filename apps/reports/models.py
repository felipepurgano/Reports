from django.db import models
from apps.connections.models import Connection
from apps.core.models import BaseModel


class Report(BaseModel):
    """Modelo para relatórios."""
    OUTPUT_FORMAT_CHOICES = [
        ('xlsx', 'Excel (.xlsx)'),
        ('csv', 'CSV'),
        ('pdf', 'PDF'),
        ('xml', 'XML'),
    ]
    
    name = models.CharField(max_length=100)
    connection = models.ForeignKey(
        Connection,
        on_delete=models.CASCADE,
        related_name='reports'
    )
    sql_query = models.TextField()
    output_format = models.CharField(
        max_length=10,
        choices=OUTPUT_FORMAT_CHOICES,
        default='xlsx'
    )
    is_active = models.BooleanField(default=True)
    
    class Meta:
        verbose_name = 'Relatório'
        verbose_name_plural = 'Relatórios'
        ordering = ['-created_at']
    
    def __str__(self):
        return self.name
