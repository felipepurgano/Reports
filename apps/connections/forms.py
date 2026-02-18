from django import forms
from .models import Connection


class ConnectionForm(forms.ModelForm):
    """Formulário para criar/editar conexões."""
    
    class Meta:
        model = Connection
        fields = ['name', 'db_type', 'host', 'port', 'database', 'username', 'password']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control'}),
            'db_type': forms.Select(attrs={'class': 'form-control'}),
            'host': forms.TextInput(attrs={'class': 'form-control'}),
            'port': forms.TextInput(attrs={'class': 'form-control'}),
            'database': forms.TextInput(attrs={'class': 'form-control'}),
            'username': forms.TextInput(attrs={'class': 'form-control'}),
            'password': forms.PasswordInput(attrs={'class': 'form-control'}),
        }
