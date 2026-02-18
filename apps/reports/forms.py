from django import forms
from .models import Report
from apps.connections.models import Connection


class ReportForm(forms.ModelForm):
    """Formulário para criar/editar relatórios."""
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['connection'].queryset = Connection.objects.order_by('name')
        self.fields['connection'].widget.attrs['class'] = 'form-control'
        self.fields['sql_query'].widget.attrs.update({
            'class': 'form-control',
            'rows': 6,
            'placeholder': 'SELECT * FROM tabela'
        })
        self.fields['sql_query'].help_text = 'Use apenas comandos SELECT. Múltiplas queries não são permitidas.'
    
    class Meta:
        model = Report
        fields = ['name', 'connection', 'sql_query', 'output_format']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control'}),
            'output_format': forms.Select(attrs={'class': 'form-control'}),
        }
