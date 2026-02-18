# Exemplos de Uso do Sistema de Permissões

## 1. Usando a Permissão no Decorador

```python
from apps.utils.decorators import permission_required
from django.shortcuts import render

# Apenas usuários com permissão 'create_queries' podem acessar
@permission_required('create_queries')
def create_report(request):
    """View para criar um novo relatório (requer permissão create_queries)."""
    # Código aqui
    return render(request, 'reports/create.html')

# Usuários com qualquer uma dessas permissões podem acessar
@permission_required('view_download', 'create_queries')
def view_report(request, report_id):
    """View para visualizar relatório (requer ao menos uma permissão)."""
    # Código aqui
    return render(request, 'reports/view.html')
```

## 2. Verificando Permissão no Código

```python
from django.shortcuts import render, redirect
from django.contrib import messages

def report_export(request, report_id):
    """View para exportar relatório."""
    # Verificar permissão inline
    if not request.user.profile.has_permission('manage_extensions'):
        messages.error(request, 'Você não tem permissão para alterar formato de exportação.')
        return redirect('reports:view', report_id=report_id)
    
    # Código para exportar
    return render(request, 'reports/export.html')
```

## 3. Verificando Permissão em Templates

```html
{% if request.user.profile.has_permission 'create_queries' %}
    <div class="create-section">
        <a href="{% url 'reports:create' %}" class="btn btn-primary">
            <i class="bi bi-plus"></i> Novo Relatório
        </a>
    </div>
{% endif %}

{% if request.user.profile.has_permission 'view_download' %}
    <div class="download-section">
        <a href="..." class="btn btn-success">
            <i class="bi bi-download"></i> Baixar
        </a>
    </div>
{% endif %}
```

## 4. Role-based Access (Ainda suportado)

O decorador `role_required` ainda funciona para controle baseado em cargos:

```python
from apps.utils.decorators import role_required

@role_required('ADMIN', 'TI')
def manage_connections(request):
    """Apenas ADMIN e TI podem gerenciar conexões."""
    # Código aqui
    pass
```

## 5. Combinando Decoradores

```python
from apps.utils.decorators import role_required, permission_required
from django.contrib.auth.decorators import login_required

# O usuário deve estar logado, ter role ADMIN, E ter permissão específica
@login_required
@role_required('ADMIN')
@permission_required('manage_users')
def admin_settings(request):
    """Apenas ADMIN com permissão manage_users podem acessar."""
    pass
```

## 6. Verificação Dinâmica com Variável de Contexto

```python
def report_list(request):
    """Listar relatórios com funcionalidades baseadas em permissões."""
    
    context = {
        'reports': Report.objects.all(),
        'can_create': request.user.profile.has_permission('create_queries'),
        'can_delete': request.user.profile.has_permission('delete_reports'),
        'can_download': request.user.profile.has_permission('view_download'),
    }
    
    return render(request, 'reports/list.html', context)
```

Template:
```html
{% for report in reports %}
    <div class="report-card">
        <h3>{{ report.name }}</h3>
        
        {% if can_create %}
            <a href="{% url 'reports:edit' report.id %}" class="btn btn-warning">Editar</a>
        {% endif %}
        
        {% if can_download %}
            <a href="{% url 'reports:export' report.id %}" class="btn btn-success">Baixar</a>
        {% endif %}
        
        {% if can_delete %}
            <a href="{% url 'reports:delete' report.id %}" class="btn btn-danger">Deletar</a>
        {% endif %}
    </div>
{% endfor %}
```

## 7. Verificação em ListView/DetailView

```python
from django.views.generic import ListView, DetailView
from apps.reports.models import Report
from apps.utils.decorators import permission_required

class ReportListView(ListView):
    model = Report
    template_name = 'reports/list.html'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['can_create'] = self.request.user.profile.has_permission('create_queries')
        context['can_delete'] = self.request.user.profile.has_permission('delete_reports')
        return context

# Para class-based views, pode usar method_decorator
from django.utils.decorators import method_decorator

class ReportCreateView(CreateView):
    model = Report
    
    @method_decorator(permission_required('create_queries'))
    def dispatch(self, *args, **kwargs):
        return super().dispatch(*args, **kwargs)
```

## Códigos de Permissão Disponíveis

- `create_queries` - Criar e editar SELECTs
- `view_download` - Visualizar e baixar relatórios
- `manage_extensions` - Alterar extensões de relatórios
- `manage_connections` - Gerenciar conexões com banco de dados
- `manage_users` - Gerenciar usuários e permissões
- `delete_reports` - Deletar relatórios

## Boas Práticas

1. **Use decoradores para views inteiras:**
   ```python
   @permission_required('create_queries')
   def create_report(request):
       pass
   ```

2. **Use verificação inline para lógica condicional:**
   ```python
   if request.user.profile.has_permission('manage_extensions'):
       # Processar
   ```

3. **Use variáveis de contexto para templates:**
   ```python
   context['can_export'] = request.user.profile.has_permission('manage_extensions')
   ```

4. **Combine com `login_required` se necessário:**
   ```python
   @login_required
   @permission_required('create_queries')
   def view(request):
       pass
   ```

5. **Sempre log quando negar acesso:**
   ```python
   if not request.user.profile.has_permission('delete_reports'):
       messages.warning(request, 'Você não tem permissão para deletar este item.')
       return redirect('reports:list')
   ```

---

**Desenvolvido para:** Sistema de Relatórios Django
**Data:** Fevereiro 2026
