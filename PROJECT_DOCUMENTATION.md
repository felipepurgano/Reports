# 📚 Documentação do Projeto - Sistema de Relatórios Django

## Índice
1. [Visão Geral](#visão-geral)
2. [Conversão Flask para Django](#conversão-flask-para-django)
3. [Estrutura do Projeto](#estrutura-do-projeto)
4. [Arquitetura e Apps](#arquitetura-e-apps)
5. [Fluxo de Autenticação](#fluxo-de-autenticação)
6. [Sistema de Relatórios](#sistema-de-relatórios)
7. [Gerenciamento de Conexões](#gerenciamento-de-conexões)
8. [Permissões e Roles](#permissões-e-roles)
9. [Correções Implementadas](#correções-implementadas)
10. [Guia de Uso](#guia-de-uso)

---

## Visão Geral

**Sistema de Relatórios Django** é uma aplicação web moderna para gerenciar, criar e exportar relatórios SQL a partir de múltiplos bancos de dados.

### Objetivos Principais
- ✅ Gerenciar conexões com diferentes bancos de dados (SQLite, MySQL, PostgreSQL, SQL Server)
- ✅ Criar e executar queries SQL seguras
- ✅ Exportar relatórios em múltiplos formatos (Excel, CSV, PDF, XML)
- ✅ Controlar acesso via sistema de roles (ADMIN, TI, USUARIO)
- ✅ Fornecer interface intuitiva e responsiva

### Stack Tecnológico
- **Backend**: Django 5.2.9 (Python 3.11+)
- **Frontend**: HTML5, Bootstrap 5, CSS3
- **Banco de Dados**: SQLite (padrão), suporte para MySQL, PostgreSQL, SQL Server
- **Exportação**: Pandas, ReportLab, OpenPyXL
- **ORM**: Django ORM com SQLAlchemy para conexões externas

---

## Conversão Flask para Django

### Por que Django?

O projeto foi convertido de Flask para Django porque:

1. **Escalabilidade**: Django oferece uma estrutura completa e robusta para aplicações maiores
2. **ORM Poderoso**: Django ORM é mais completo que SQLAlchemy puro em Flask
3. **Admin Interface**: Django Admin automático para gerenciar dados
4. **Sistema de Permissões**: Built-in em Django
5. **Segurança**: Proteções CSRF, XSS, SQL Injection já integradas
6. **Comunidade**: Eco-sistema maior de pacotes e suporte

### Diferenças Estruturais: Flask vs Django

#### Flask (Estrutura Original)
```
projeto_flask/
├── app.py                 # Arquivo principal da app
├── config.py             # Configurações
├── requirements.txt      # Dependências
├── static/               # Arquivos estáticos
├── templates/            # Templates HTML
├── models/               # Modelos (SQLAlchemy)
└── routes/               # Rotas/Views
```

#### Django (Estrutura Atual)
```
sistema_relatorios_django/
├── manage.py             # Script de gerenciamento
├── config/               # Configurações do projeto
│   ├── settings.py       # Todas as configs
│   ├── urls.py          # URLs globais
│   └── wsgi.py/asgi.py  # Entrypoints
├── apps/                 # Apps Django modulares
│   ├── core/            # Funcionalidades principais
│   ├── auth/            # Autenticação e autorização
│   ├── connections/     # Gerenciar conexões BD
│   ├── reports/         # Sistema de relatórios
│   └── utils/           # Utilitários
├── templates/            # Templates compartilhados
├── static/               # Arquivos estáticos
└── requirements.txt      # Dependências
```

### Mapeamento de Componentes

| Flask | Django | Localização |
|-------|--------|-------------|
| `app.py` | `manage.py + config/wsgi.py` | Root + `config/` |
| `config.py` | `config/settings.py` | `config/settings.py` |
| `models/` | `apps/*/models.py` | Cada app |
| `routes/` | `apps/*/views.py` | Cada app |
| `templates/` | `templates/` | `templates/` |
| Decoradores | Combinação de decoradores | `apps/utils/decorators.py` |

---

## Estrutura do Projeto

### Organização de Pastas

```
c:\Users\Felipe\Projetos\sistema_relatorios_django/
│
├── 📄 manage.py                          # Utilitário de linha de comando Django
├── 📄 requirements.txt                   # Dependências do projeto
├── 📄 init_project.py                    # Script de inicialização
├── 📄 quickstart.py                      # Guia rápido
│
├── 📁 config/                            # Configuração central do Django
│   ├── __init__.py
│   ├── settings.py                       # Configurações principais
│   ├── urls.py                           # Roteamento global
│   ├── wsgi.py                           # Entrypoint WSGI
│   └── asgi.py                           # Entrypoint ASGI
│
├── 📁 apps/                              # Aplicações Django modulares
│   ├── core/                             # App principal
│   │   ├── models.py                     # BaseModel com timestamps
│   │   ├── views.py                      # Dashboard e views principais
│   │   ├── urls.py                       # Rotas do core
│   │   ├── admin.py                      # Registros no admin
│   │   └── ...
│   │
│   ├── auth/                             # Autenticação e autorização
│   │   ├── models.py                     # Role, UserProfile
│   │   ├── views.py                      # Login, logout, registro
│   │   ├── forms.py                      # Formulários de auth
│   │   ├── urls.py                       # Rotas de autenticação
│   │   └── management/
│   │       └── commands/
│   │           └── init_app.py           # Comando customizado
│   │
│   ├── connections/                      # Gerenciar conexões BD
│   │   ├── models.py                     # Model Connection
│   │   ├── views.py                      # CRUD de conexões
│   │   ├── forms.py                      # Form de conexão
│   │   ├── urls.py                       # Rotas (/admin-panel/)
│   │   ├── admin.py                      # Admin registration
│   │   └── ...
│   │
│   ├── reports/                          # Sistema de relatórios
│   │   ├── models.py                     # Model Report
│   │   ├── views.py                      # CRUD e execução de relatórios
│   │   ├── forms.py                      # Form de relatório
│   │   ├── urls.py                       # Rotas (/reports/)
│   │   ├── utils.py                      # Funções de exportação
│   │   ├── sql_validator.py              # Validação de SQL
│   │   └── ...
│   │
│   └── utils/                            # Utilitários globais
│       ├── decorators.py                 # @role_required etc
│       └── ...
│
├── 📁 templates/                         # Templates HTML compartilhados
│   ├── base.html                         # Template base
│   ├── dashboard.html                    # Dashboard principal
│   ├── auth/                             # Templates de autenticação
│   │   └── login.html
│   ├── admin/                            # Templates de conexões
│   │   ├── connections.html
│   │   ├── connection_form.html
│   │   └── ...
│   ├── reports/                          # Templates de relatórios
│   │   ├── index.html
│   │   ├── report_form.html
│   │   └── view.html
│   └── partials/                         # Componentes reutilizáveis
│
├── 📁 static/                            # Arquivos estáticos
│   ├── css/
│   │   └── style.css                     # Estilos customizados
│   ├── js/
│   └── img/
│
├── db.sqlite3                            # Banco de dados (desenvolvimento)
└── 📁 media/                             # Upload de mídia
```

---

## Arquitetura e Apps

### 1. App `core` - Funcionalidades Principais

**Responsabilidades:**
- Dashboard da aplicação
- Modelos base com timestamps
- Configurações globais

**Arquivos principais:**
- `models.py`: `BaseModel` com campos `created_at` e `updated_at`
- `views.py`: Dashboard com estatísticas
- `urls.py`: Rotas principais

**Fluxo:**
```
/ → redireciona para /core/dashboard/
/dashboard/ → Dashboard (requer login)
```

---

### 2. App `auth` - Autenticação e Autorização

**Modelos:**
```python
# Role - Define papéis de usuário
class Role(models.Model):
    name: CharField  # ADMIN, TI, USUARIO

# UserProfile - Extensão do User padrão
class UserProfile(models.Model):
    user: OneToOneField(User)
    role: ForeignKey(Role)
```

**Views:**
- `login()` - Autenticação com username/password
- `logout()` - Encerrar sessão
- `register()` - Registro de novos usuários (futuro)

**Segurança:**
- Login obrigatório: `@login_required`
- Verificação de roles: `@role_required('ADMIN', 'TI')`
- Senhas hasheadas com PBKDF2

**Comando Customizado:**
```bash
# Cria roles e usuário admin padrão
python manage.py init_app
```

---

### 3. App `connections` - Gerenciar Conexões BD

**Modelo:**
```python
class Connection(models.Model):
    name: CharField              # Nome da conexão
    db_type: CharField           # sqlite, mysql, postgres, sqlserver
    host: CharField              # Host do servidor
    port: CharField              # Porta
    database: CharField          # Nome do BD
    username: CharField          # Usuário
    password: CharField          # Senha (criptografada)
    created_at: DateTimeField    # Data de criação
    updated_at: DateTimeField    # Data de atualização
```

**Views (CRUD):**
- `connections_list()` - Lista todas as conexões
- `connection_create()` - Criar nova conexão
- `connection_edit()` - Editar conexão existente
- `connection_delete()` - Deletar conexão

**Permissões:**
- Visualizar: ADMIN, TI
- Criar/Editar/Deletar: ADMIN, TI

**Engine SQLAlchemy:**
- Método `get_engine()` cria engine dinamicamente
- Suporta 4 tipos de BD diferentes
- Conexão testada antes de salvar

**URLs:**
```
/admin-panel/connections/           → Lista
/admin-panel/connections/create/     → Criar
/admin-panel/connections/<id>/edit/  → Editar
/admin-panel/connections/<id>/delete/ → Deletar
```

---

### 4. App `reports` - Sistema de Relatórios

**Modelo:**
```python
class Report(BaseModel):
    name: CharField           # Nome do relatório
    connection: ForeignKey    # Qual BD usar
    sql_query: TextField      # Query SQL
    output_format: CharField  # xlsx, csv, pdf, xml
    is_active: BooleanField   # Ativo/inativo
```

**Views:**
- `reports_list()` - Mostrar todos relatórios
- `report_view()` - Visualizar dados do relatório
- `report_create()` - Criar novo relatório
- `report_edit()` - Editar relatório
- `report_delete()` - Deletar relatório
- `report_execute()` - Executar e exportar

**Segurança SQL:**
- Validação: apenas SELECT permitido
- Proteção: não permite múltiplas queries
- Sanitização parametrizada

**Formatos de Exportação:**
- **Excel (.xlsx)**: Pandas + OpenPyXL
- **CSV**: Pandas
- **PDF**: ReportLab
- **XML**: ElementTree

**URLs:**
```
/reports/                    → Lista
/reports/<id>/view/          → Visualizar
/reports/create/             → Criar
/reports/<id>/edit/          → Editar
/reports/<id>/delete/        → Deletar
/reports/<id>/execute/       → Executar e exportar
/reports/<id>/download/      → Download do arquivo
```

---

### 5. App `utils` - Utilitários Globais

**Decoradores:**
```python
@role_required('ADMIN')           # Verifica se user tem role ADMIN
@role_required('ADMIN', 'TI')     # Verifica se tem ADMIN OU TI
```

---

## Fluxo de Autenticação

### 1. Login

```
┌─────────────────┐
│   User acessa   │
│  http://site    │
└────────┬────────┘
         │
         ▼
┌─────────────────────┐
│ Middleware verifica │
│  se está logado     │
└────────┬────────────┘
         │
         ├─── SIM ──────────────────► Dashboard
         │
         └─── NÃO ──────────────────► Redireciona login
                                     │
                                     ▼
                            ┌─────────────────┐
                            │  Exibe form     │
                            │  username/pass  │
                            └────────┬────────┘
                                     │
                                     ▼
                            ┌─────────────────────┐
                            │ Valida credenciais  │
                            │ (Django auth)       │
                            └────────┬────────────┘
                                     │
                                     ├─── INVÁLIDO ──► Erro
                                     │
                                     └─── VÁLIDO ────────┐
                                              │           │
                                    ┌─────────▼─────────┐ │
                                    │ Cria sessão/cookie│ │
                                    └─────────┬─────────┘ │
                                              │           │
                                    ┌─────────▼─────────┐ │
                                    │ Redireciona para  │ │
                                    │   dashboard       │ │
                                    └───────────────────┘ │
                                              ▲           │
                                              │___________│
```

### 2. Controle de Acesso por Role

```python
# Na view
@login_required
@role_required('ADMIN', 'TI')
def connections_list(request):
    # Apenas ADMIN ou TI podem acessar
    pass

# No template
{% if user.profile.role.name in 'ADMIN,TI' %}
    <a href="...">Gerenciar Conexões</a>
{% endif %}
```

---

## Sistema de Relatórios

### Fluxo Completo de um Relatório

```
1. Usuario clica em "Novo Relatório"
                ▼
2. Preenche formulário
   - Nome do relatório
   - Seleciona conexão BD
   - Escreve query SQL
   - Escolhe formato de saída
                ▼
3. Valida SQL
   - Verifica se é SELECT apenas
   - Verifica se não tem múltiplas queries
   - Verifica sintaxe
                ▼
4. Salva no banco de dados
                ▼
5. Usuario executa relatório
                ▼
6. Executa query na BD externa
   - Conecta usando Connection.get_engine()
   - Executa query
   - Traz resultados para Pandas DataFrame
                ▼
7. Exporta para formato escolhido
   - Excel: usa OpenPyXL + Pandas
   - CSV: usa Pandas .to_csv()
   - PDF: usa ReportLab
   - XML: usa ElementTree
                ▼
8. Retorna arquivo para download
```

---

## Gerenciamento de Conexões

### Fluxo de Criação de Conexão

```
1. Usuario vai em Gerenciar Conexões
                ▼
2. Clica em "Nova Conexão"
                ▼
3. Preenche formulário
   - Nome (ex: "BD Produção")
   - Tipo (MySQL/PostgreSQL/etc)
   - Host (ex: 192.168.1.100)
   - Porta (ex: 3306)
   - Banco (ex: relatorios_db)
   - Usuário (ex: admin)
   - Senha (ex: *****)
                ▼
4. Django valida e testa conexão
   - Cria engine SQLAlchemy
   - Tenta conectar
   - Se falhar → Erro
   - Se suceder → Continua
                ▼
5. Salva no banco (senha criptografada)
                ▼
6. Disponível para usar em Relatórios
```

---

## Permissões e Roles

### Sistema de Roles

```
┌──────────────┐
│    ADMIN     │  ✓ Tudo              (super user)
└──────────────┘

┌──────────────┐
│      TI      │  ✓ Gerenciar conexões
└──────────────┘  ✓ Criar relatórios

┌──────────────┐
│   USUARIO    │  ✓ Ver relatórios
└──────────────┘  ✓ Executar relatórios
                   ✗ Criar/editar/deletar
```

### Configuração por View

```python
# Apenas ADMIN
@role_required('ADMIN')
def admin_panel(request):
    pass

# ADMIN ou TI
@role_required('ADMIN', 'TI')
def manage_connections(request):
    pass

# Qualquer usuário logado
@login_required
def view_reports(request):
    pass
```

---

## Correções Implementadas

### ❌ Problema 1: Duplicação de Labels `admin`

**Erro:**
```
django.core.exceptions.ImproperlyConfigured: 
Application labels aren't unique, duplicates: admin
```

**Causa:**
- Django tem `django.contrib.admin` nativo
- Projeto tinha `apps.admin` customizado

**Solução:**
```
apps/admin/       →  apps/connections/
'apps.admin'      →  'apps.connections'
app_name='admin'  →  app_name='connections'
```

---

### ❌ Problema 2: Módulos Faltantes

**Erro:**
```
ModuleNotFoundError: No module named 'sqlalchemy'
ModuleNotFoundError: No module named 'pandas'
```

**Causa:**
- Dependências não instaladas
- `requirements.txt` incompleto

**Solução:**
```bash
# Adicionou ao requirements.txt
sqlalchemy==2.0.23
pyodbc

# Instalou
pip install -r requirements.txt
```

---

### ❌ Problema 3: Migrações Não Criadas

**Erro:**
```
sqlite3.OperationalError: no such table: user_auth_role
```

**Causa:**
- Apps customizados não tinham migrações
- Banco não tinha tabelas

**Solução:**
```bash
# Criar migrações
python manage.py makemigrations user_auth connections reports

# Aplicar ao BD
python manage.py migrate
```

---

### ❌ Problema 4: URL Reversal com Namespace Errado

**Erro:**
```
NoReverseMatch at /
Reverse for 'connections_list' not found. 
'connections_list' is not a valid view function or pattern name.
```

**Causa:**
- Templates usavam `{% url 'admin:connections_list' %}`
- Mas o namespace era `'connections'` (após correção anterior)
- Conflito com Django admin namespace

**Solução:**
```
Atualizou namespace em:
- apps/connections/urls.py         (app_name = 'connections')
- templates/base.html              (admin:... → connections:...)
- templates/admin/connection_form.html (admin:... → connections:...)
- apps/connections/views.py        (redirect('admin:...' → 'connections:...'))
```

---

## Guia de Uso

### Instalação Inicial

```bash
# 1. Clone o projeto
git clone <repo>
cd sistema_relatorios_django

# 2. Instale dependências
pip install -r requirements.txt

# 3. Inicie o projeto
python init_project.py

# Isso executará:
# - python manage.py migrate        (cria tabelas)
# - python manage.py init_app       (cria roles e admin)
```

### Comando Gerenciamento

```bash
# Rodar servidor desenvolvimento
python manage.py runserver

# Acessar http://localhost:8000

# Credenciais padrão:
# Username: admin
# Senha: admin123
```

### Criar Novo Relatório

```
1. Login como admin@relatorios.local / admin123
2. Menu lateral → Relatórios → Novo Relatório
3. Preenchma:
   - Nome: "Vendas do Mês"
   - Conexão: Selecione BD
   - SQL: SELECT * FROM vendas WHERE mes=12
   - Formato: Excel
4. Clique "Salvar"
5. Execute relatório
6. Escolha formato desejado
7. Download automático
```

### Criar Nuva Conexão

```
1. Menu lateral → Conexões
2. Clique "Nova Conexão"
3. Preencha:
   - Nome: "MySQL Produção"
   - Tipo: MySQL
   - Host: 192.168.1.10
   - Porta: 3306
   - Banco: relatorios
   - Usuário: root
   - Senha: ****
4. Salvar
```

### Gerenciar Usuários (admin)

```
1. Menu lateral → Usuários
2. Opções:
   - Criar novo
   - Editar existente
   - Deletar
   - Alterar role
```

---

## Estrutura de Arquivos - Detalhamento

### `config/settings.py`

```python
# Configurações principais do Django

INSTALLED_APPS = [
    'django.contrib.admin',          # Admin padrão
    'django.contrib.auth',           # Autenticação
    'django.contrib.contenttypes',   # Content types
    'django.contrib.sessions',       # Sessões
    'django.contrib.messages',       # Mensagens
    'django.contrib.staticfiles',    # Arquivos estáticos
    
    # Nossos apps
    'apps.core',                     # App principal
    'apps.auth',                     # Autenticação customizada
    'apps.reports',                  # Relatórios
    'apps.connections',              # Conexões BD
]

# Banco de dados (padrão SQLite)
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}

# Autenticação
AUTH_USER_MODEL = 'auth.User'  # Usa User padrão
LOGIN_URL = 'auth:login'
LOGIN_REDIRECT_URL = 'core:dashboard'
```

### `config/urls.py`

```python
# Agregador de URLs

urlpatterns = [
    path('admin/', admin.site.urls),           # Django admin
    path('auth/', include('apps.auth.urls')),  # Login/logout
    path('reports/', include('apps.reports.urls')),  # Relatórios
    path('admin-panel/', include('apps.connections.urls')), # Gerenciar
    path('', include('apps.core.urls')),       # Dashboard principal
]
```

### Templates Base

#### `templates/base.html`
- Template base para todas as páginas
- Sidebar com navegação
- Alertas/mensagens
- Bootstrap 5

#### `templates/dashboard.html`
- Dashboard principal (requer login)
- Estatísticas
- Quick links

---

## Variáveis de Ambiente

```bash
# .env (não versionado)
DEBUG=True
SECRET_KEY=sua-chave-secreta
ALLOWED_HOSTS=localhost,127.0.0.1
DATABASE_URL=sqlite:///db.sqlite3
```

---

## Depuração

### Erros Comuns

**1. "No module named 'X'"**
```bash
# Solução
pip install -r requirements.txt
```

**2. "Duplicate app labels"**
```bash
# Solução: Renomear app ou mudar label em apps.py
app_name = 'custom_name'
```

**3. "Table does not exist"**
```bash
# Solução
python manage.py makemigrations
python manage.py migrate
```

**4. "Login required"**
```bash
# Solução: User não logado, acesse /auth/login
```

---

## Desenvolvimento Futuro

### Melhorias Planejadas
- [ ] API REST (Django REST Framework)
- [ ] Agendamento de relatórios (Celery)
- [ ] Gráficos interativos (Chart.js/Plotly)
- [ ] Auditoria de ações
- [ ] 2FA (autenticação de dois fatores)
- [ ] Temas customizáveis
- [ ] Suporte a LDAP/SSO

### Boas Práticas
- Usar `apps.py` para configuração de cada app
- Signals para lógica automática
- Middleware para funcionalidades transversais
- Cache para otimizar queries pesadas
- Logging estruturado

---

## Referências

### Documentação Oficial
- [Django Docs](https://docs.djangoproject.com/)
- [Django Models](https://docs.djangoproject.com/en/5.2/topics/db/models/)
- [Django Views](https://docs.djangoproject.com/en/5.2/topics/http/views/)
- [Django ORM](https://docs.djangoproject.com/en/5.2/topics/db/)

### Pacotes Utilizados
- **django**: Web framework
- **django-environ**: Variáveis de ambiente
- **sqlalchemy**: ORM para BDs externos
- **pandas**: Manipulação de dados
- **openpyxl**: Exportação Excel
- **reportlab**: Geração de PDF
- **psycopg2**: Conector PostgreSQL
- **PyMySQL**: Conector MySQL
- **pyodbc**: Conector SQL Server

---

## Autor e Versão

**Projeto**: Sistema de Relatórios Django  
**Versão**: 1.0.0  
**Data**: Fevereiro 2026  
**Framework**: Django 5.2.9  
**Python**: 3.11+  

---

## Dúvidas Frequentes (FAQ)

### P: Por que mudar de Flask para Django?
**R**: Django oferece mais funcionalidades built-in (admin, permissões, ORM), melhor segurança e escalabilidade.

### P: Posso adicionar novos apps?
**R**: Sim! Use `python manage.py startapp nome_app` e configure em `settings.py`.

### P: Como conectar BD externo?
**R**: Via app "Conexões" na interface ou via `Connection` model.

### P: Onde fica o banco de dados?
**R**: Padrão em `db.sqlite3` na raiz. Para produção, configure `DATABASES` em `settings.py`.

### P: Como fazer deploy?
**R**: Use Gunicorn/uWSGI com Nginx. Veja documentação Django deployment.

---

**Fim da Documentação**
