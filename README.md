# Sistema de Relatórios - Django

Projeto convertido de Flask para Django. Sistema web para criar e gerenciar relatórios de bancos de dados.

## 🚀 Começando

### Pré-requisitos

- Python 3.8+
- pip ou pipenv
- Um banco de dados (SQLite padrão, ou MySQL, PostgreSQL, SQL Server)

### Instalação

1. **Clone ou copie o projeto:**

```bash
cd sistema_relatorios_django
```

2. **Crie um ambiente virtual:**

```bash
python -m venv venv

# No Windows
venv\Scripts\activate

# No Linux/Mac
source venv/bin/activate
```

3. **Instale as dependências:**

```bash
pip install -r requirements.txt
```

4. **Configure o arquivo .env (opcional):**

```bash
cp .env.example .env
# Edite .env conforme necessário
```

5. **Execute as migrações:**

```bash
python manage.py migrate
```

6. **Inicialize a aplicação (cria roles e usuário admin):**

```bash
python manage.py init_app
```

Ou execute o script:

```bash
python init_project.py
```

7. **Crie um superusuário (opcional, se não usou init_app):**

```bash
python manage.py createsuperuser
```

8. **Inicie o servidor de desenvolvimento:**

```bash
python manage.py runserver
```

A aplicação estará disponível em: http://localhost:8000/

### Primeira Execução

- Acesse http://localhost:8000/auth/login/
- Login padrão:
  - **Usuário:** admin
  - **Senha:** admin123

⚠️ **Altere a senha padrão em produção!**

## 📚 Estrutura do Projeto

```
sistema_relatorios_django/
├── config/                 # Configuração Django
│   ├── settings.py        # Configurações principais
│   ├── urls.py            # URLs principais
│   ├── wsgi.py            # WSGI para produção
│   └── asgi.py            # ASGI para produção
├── apps/                   # Aplicações Django
│   ├── core/              # Dashboard e páginas principais
│   ├── auth/              # Autenticação e papéis (roles)
│   ├── admin/             # Gerenciamento de conexões
│   ├── reports/           # Sistema de relatórios
│   └── utils/             # Utilidades e decoradores
├── templates/             # Templates HTML
├── static/                # Arquivos estáticos (CSS, JS)
├── media/                 # Arquivos de mídia
├── manage.py              # Comando Django
├── requirements.txt       # Dependências
└── README.md              # Este arquivo
```

## 🎯 Funcionalidades

### Autenticação
- ✅ Login/Logout
- ✅ Controle de acesso por Role (ADMIN, TI, USUARIO)
- ✅ Gerenciamento de usuários (admin)

### Relatórios
- ✅ Criar relatórios com queries SQL
- ✅ Validação de SQL (apenas SELECT)
- ✅ Visualizar com paginação
- ✅ Filtros por data
- ✅ Exportar para Excel
- ✅ Exportar para CSV

### Conexões
- ✅ Gerenciar conexões com bancos de dados
- ✅ Suporte para: SQLite, MySQL, PostgreSQL, SQL Server
- ✅ Testes de conexão

## 🔧 Configuração Avançada

### Banco de Dados

Por padrão, o projeto usa SQLite. Para usar outro banco:

Edite `config/settings.py`:

```python
# MySQL
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',
        'NAME': 'relatorios',
        'USER': 'usuario',
        'PASSWORD': 'senha',
        'HOST': 'localhost',
        'PORT': '3306',
    }
}

# PostgreSQL
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'relatorios',
        'USER': 'usuario',
        'PASSWORD': 'senha',
        'HOST': 'localhost',
        'PORT': '5432',
    }
}
```

### Segurança em Produção

Edite `config/settings.py` ou `.env`:

```python
DEBUG = False
SECRET_KEY = 'seu-chave-secreta-muito-aleatoria'
ALLOWED_HOSTS = ['seu-dominio.com', 'www.seu-dominio.com']

SECURE_SSL_REDIRECT = True
SESSION_COOKIE_SECURE = True
CSRF_COOKIE_SECURE = True
```

## 🛠️ Comandos Úteis

```bash
# Criar migrações
python manage.py makemigrations

# Aplicar migrações
python manage.py migrate

# Criar superusuário
python manage.py createsuperuser

# Shell interativo Django
python manage.py shell

# Cooletar arquivos estáticos
python manage.py collectstatic

# Inicializar dados (roles, admin)
python manage.py init_app

# Executar testes
python manage.py test
```

## 🔐 Roles/Papéis

Três papéis estão disponíveis:

| Papel | Descrição |
|-------|-----------|
| **ADMIN** | Acesso total: criar/editar/deletar usuários, conexões e relatórios |
| **TI** | Gerenciar conexões e criar/editar relatórios |
| **USUARIO** | Visualizar e exportar relatórios existentes |

## 📊 Validação de SQL

O sistema valida SQL para segurança:

- ✅ Apenas comandos **SELECT** e **WITH** são permitidos
- ❌ Bloqueia: INSERT, UPDATE, DELETE, DROP, ALTER, CREATE, etc.
- ❌ Bloqueia múltiplos comandos (`;`)
- ✅ Valida sintaxe antes de criar o relatório

## 🐛 Troubleshooting

### Erro: "No module named 'django'"

```bash
pip install -r requirements.txt
```

### Erro: "No such table"

```bash
python manage.py migrate
```

### Erro de conexão com banco de dados externo

Verifique as credenciais em:
- `config/settings.py` (DATABASES)
- `.env`
- Permissões de firewall

### Problema: Templates não encontrados

Certifique-se que a pasta `templates/` está no diretório raiz do projeto:

```bash
# Deve existir
ls templates/
```

## 📝 Migração do Flask

Este projeto foi convertido de Flask para Django. As principais mudanças:

| Flask | Django |
|-------|--------|
| Blueprints | Apps Django |
| Flask-SQLAlchemy | Django ORM |
| Flask-WTF Forms | Django Forms |
| Flask-Login | Django Auth |
| Jinja2 Templates | Django Templates |
| flask run | python manage.py runserver |

### Compatibilidade

- ✅ Modelos mantêm a mesma estrutura
- ✅ Lógica de negócio preservada
- ✅ Templates adaptados para sintaxe Django
- ✅ Funcionalidades mantidas

## 🚀 Deploy

### Desenvolvimento

```bash
python manage.py runserver
```

### Produção com Gunicorn

```bash
pip install gunicorn

gunicorn config.wsgi --bind 0.0.0.0:8000
```

### Com Nginx

Configure Nginx como reverse proxy para o Gunicorn.

### Docker

Crie um `Dockerfile`:

```dockerfile
FROM python:3.10

WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .

CMD ["gunicorn", "config.wsgi", "--bind", "0.0.0.0:8000"]
```

## 📞 Suporte

Para problemas ou dúvidas, consulte:

- [Documentação Django](https://docs.djangoproject.com/)
- [Django REST Framework](https://www.django-rest-framework.org/)
- [Stack Overflow - Django Tag](https://stackoverflow.com/questions/tagged/django)

## 📄 Licença

Este projeto pode ser usado e modificado conforme necessário.

---

**Versão:** 1.0.0  
**Última atualização:** 2026-02-12  
**Status:** ✅ Operacional
