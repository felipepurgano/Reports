from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from .models import UserProfile, Permission, Role


class LoginForm(forms.Form):
    """Formulário de login."""
    username = forms.CharField(
        max_length=100,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Usuário',
            'autofocus': True
        })
    )
    password = forms.CharField(
        widget=forms.PasswordInput(attrs={
            'class': 'form-control',
            'placeholder': 'Senha'
        })
    )


class UserForm(UserCreationForm):
    """Formulário para criar/editar usuários."""
    username = forms.CharField(
        max_length=100,
        widget=forms.TextInput(attrs={'class': 'form-control'})
    )
    email = forms.EmailField(
        required=False,
        widget=forms.EmailInput(attrs={'class': 'form-control'})
    )
    password1 = forms.CharField(
        label='Senha',
        widget=forms.PasswordInput(attrs={'class': 'form-control'})
    )
    password2 = forms.CharField(
        label='Confirmação de Senha',
        widget=forms.PasswordInput(attrs={'class': 'form-control'})
    )
    
    class Meta:
        model = User
        fields = ('username', 'email', 'password1', 'password2')


class UserManagementForm(forms.ModelForm):
    """Formulário para gerenciar usuários com permissões."""
    first_name = forms.CharField(
        label='Primeiro Nome',
        max_length=150,
        required=False,
        widget=forms.TextInput(attrs={'class': 'form-control'})
    )
    last_name = forms.CharField(
        label='Sobrenome',
        max_length=150,
        required=False,
        widget=forms.TextInput(attrs={'class': 'form-control'})
    )
    email = forms.EmailField(
        required=False,
        widget=forms.EmailInput(attrs={'class': 'form-control'})
    )
    is_active = forms.BooleanField(
        label='Usuário Ativo',
        required=False,
        widget=forms.CheckboxInput(attrs={'class': 'form-check-input'})
    )
    role = forms.ModelChoiceField(
        label='Cargo/Role',
        queryset=Role.objects.all(),
        required=True,
        widget=forms.Select(attrs={'class': 'form-select'})
    )
    permissions = forms.ModelMultipleChoiceField(
        label='Permissões',
        queryset=Permission.objects.all().order_by('name'),
        required=False,
        widget=forms.CheckboxSelectMultiple()
    )
    
    class Meta:
        model = User
        fields = ('first_name', 'last_name', 'email', 'is_active')
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        if self.instance.pk:
            # Se está editando um usuário existente
            self.fields['role'].initial = self.instance.profile.role
            self.fields['permissions'].initial = self.instance.profile.permissions.all()
            self.fields['is_active'].initial = self.instance.is_active
    
    def save(self, commit=True):
        user = super().save(commit=commit)
        if commit:
            user.profile.role = self.cleaned_data.get('role')
            user.profile.permissions.set(self.cleaned_data.get('permissions', []))
            user.profile.save()
        return user


class UserCreateManagementForm(forms.Form):
    """Formulário para criar novos usuários no gerenciador."""
    username = forms.CharField(
        label='Nome de Usuário',
        max_length=150,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Digite o nome de usuário'
        })
    )
    first_name = forms.CharField(
        label='Primeiro Nome',
        max_length=150,
        required=False,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Digite o primeiro nome'
        })
    )
    last_name = forms.CharField(
        label='Sobrenome',
        max_length=150,
        required=False,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Digite o sobrenome'
        })
    )
    email = forms.EmailField(
        label='E-mail',
        required=False,
        widget=forms.EmailInput(attrs={
            'class': 'form-control',
            'placeholder': 'Digite o e-mail'
        })
    )
    password = forms.CharField(
        label='Senha',
        widget=forms.PasswordInput(attrs={
            'class': 'form-control',
            'placeholder': 'Digite a senha'
        })
    )
    role = forms.ModelChoiceField(
        label='Cargo/Role',
        queryset=Role.objects.all(),
        required=True,
        widget=forms.Select(attrs={'class': 'form-select'})
    )
    permissions = forms.ModelMultipleChoiceField(
        label='Permissões',
        queryset=Permission.objects.all(),
        required=False,
        widget=forms.CheckboxSelectMultiple(attrs={'class': 'form-check-input'})
    )
    
    def clean_username(self):
        username = self.cleaned_data['username']
        if User.objects.filter(username=username).exists():
            raise forms.ValidationError('Este nome de usuário já existe.')
        return username


class PasswordResetForm(forms.Form):
    """Formulário para resetar/alterar senha de um usuário."""
    new_password = forms.CharField(
        label='Nova Senha',
        widget=forms.PasswordInput(attrs={
            'class': 'form-control',
            'placeholder': 'Digite a nova senha',
            'autocomplete': 'new-password'
        })
    )
    confirm_password = forms.CharField(
        label='Confirme a Nova Senha',
        widget=forms.PasswordInput(attrs={
            'class': 'form-control',
            'placeholder': 'Confirme a nova senha',
            'autocomplete': 'new-password'
        })
    )
    
    def clean(self):
        cleaned_data = super().clean()
        new_password = cleaned_data.get('new_password')
        confirm_password = cleaned_data.get('confirm_password')
        
        if new_password and confirm_password:
            if new_password != confirm_password:
                raise forms.ValidationError('As senhas não coincidem.')
            
            if len(new_password) < 6:
                raise forms.ValidationError('A senha deve ter pelo menos 6 caracteres.')
        
        return cleaned_data
