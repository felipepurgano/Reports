# Guia de Migração: Flask → Django

Este documento explica como migrar dados e funcionalidades do projeto Flask original para o novo projeto Django.

## 📋 Checklist de Migração

- [ ] Backup do banco de dados Flask
- [ ] Instalação do projeto Django
- [ ] Transferência de dados
- [ ] Testes funcionais
- [ ] Atualização de dependências

## 🔄 Migração de Dados

### 1. Exportar dados do Flask

Se você tem dados no banco SQLite do Flask, exporte para CSV/SQL:

```bash
# No projeto Flask
sqlite3 instance/internal.db ".mode csv" ".output data_backup.csv" "SELECT * FROM users;"
```

### 2. Importar dados no Django

#### Opção A: Shell Django

```bash
python manage.py shell
```

```python
from django.contrib.auth.models import User
from apps.auth.models import Role, UserProfile

# Criar roles
admin_role, _ = Role.objects.get_or_create(name='ADMIN')
ti_role, _ = Role.objects.get_or_create(name='TI')

# Criar usuário
user = User.objects.create_user(username='usuario', password='senha')
UserProfile.objects.create(user=user, role=ti_role)
```

#### Opção B: Script de migração

Crie `scripts/migrate_from_flask.py`:

```python
import sqlite3
import os
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')

import django
django.setup()

from django.contrib.auth.models import User
from apps.auth.models import Role, UserProfile
from apps.admin.models import Connection
from apps.reports.models import Report

# Conectar ao banco Flask
flask_db = sqlite3.connect('../sistema_relatorios/instance/internal.db')
flask_db.row_factory = sqlite3.Row
cursor = flask_db.cursor()

# Migrar roles
print("Migrando roles...")
cursor.execute("SELECT * FROM roles")
for row in cursor.fetchall():
    Role.objects.get_or_create(name=row['name'])

# Migrar usuários
print("Migrando usuários...")
cursor.execute("SELECT * FROM users")
for row in cursor.fetchall():
    if not User.objects.filter(username=row['username']).exists():
        user = User.objects.create_user(username=row['username'])
        # Copiar hash de senha se possível
        # user.password_hash = row['password_hash']
        user.save()
        
        role = Role.objects.get(id=row['role_id'])
        UserProfile.objects.create(user=user, role=role)

# Migrar conexões
print("Migrando conexões...")
cursor.execute("SELECT * FROM connections")
for row in cursor.fetchall():
    Connection.objects.get_or_create(
        name=row['name'],
        defaults={
            'db_type': row['db_type'],
            'host': row['host'],
            'port': row['port'],
            'database': row['database'],
            'username': row['username'],
            'password': row['password'],
        }
    )

# Migrar relatórios
print("Migrando relatórios...")
cursor.execute("SELECT * FROM reports")
for row in cursor.fetchall():
    connection = Connection.objects.get(id=row['connection_id'])
    Report.objects.get_or_create(
        name=row['name'],
        defaults={
            'connection': connection,
            'sql_query': row['sql_query'],
            'output_format': row['output_format'],
            'is_active': row['is_active'],
        }
    )

print("✅ Migração concluída!")
flask_db.close()
```

Execute com:

```bash
python scripts/migrate_from_flask.py
```

### 3. Migrar Conexões de Banco

As conexões permanecem iguais - basta transferir os dados conforme acima.

## 🔐 Migração de Senhas

**IMPORTANTE:** Django usa hash de senhas diferentes do Flask.

Se você precisar migrar usuários com senhas existentes:

```python
from django.contrib.auth.hashers import make_password
from werkzeug.security import check_password_hash

# Copiar hash do Flask (NÃO recomendado por segurança)
# Melhor: requerer reset de senha ao migrar

# Opção segura: Enviar email com reset de senha
```

### Recomendação

Faça com que os usuários façam reset de senha na primeira login:

```python
# No admin Django
for user in User.objects.all():
    # Enviar email com link de reset
    from django.contrib.auth.tokens import default_token_generator
    token = default_token_generator.make_token(user)
    # Enviar token por email
```

## 📊 Comparação de Estrutura

### Usuários e Roles

| Flask | Django |
|-------|--------|
| `User` + `Role` | `User` (built-in) + `UserProfile` + `Role` |
| `user.role_id` | `user.profile.role` |
| `user.check_password()` | `user.check_password()` (igual!) |

### Relatórios

| Flask | Django |
|-------|--------|
| `Report.query.filter_by()` | `Report.objects.filter()` |
| Mesmo modelo | Mesmo modelo |

### Conexões

| Flask | Django |
|-------|--------|
| `Connection.get_engine()` | `Connection.get_engine()` (idêntico) |
| SQLAlchemy direto | SQLAlchemy + Django ORM |

## ✅ Checklist de Compatibilidade

Verifique se todas as funcionalidades foram migradas:

- [ ] Autenticação de usuários
- [ ] Controle de acesso por Role
- [ ] Criação de relatórios
- [ ] Execução de SQL
- [ ] Exportação para Excel
- [ ] Exportação para CSV
- [ ] Visualização com paginação
- [ ] Gerenciamento de conexões
- [ ] Admin interface

## 🚨 Problemas Comuns

### Problema 1: Usuários não conseguem fazer login

**Causa:** Senhas em hash diferente

**Solução:** Executar reset de senha ou usar script de migração compatível

```python
# No shell Django
from django.contrib.auth.models import User
user = User.objects.get(username='admin')
user.set_password('nova_senha')
user.save()
```

### Problema 2: Relatórios não executam

**Causa:** Diferenças na validação SQL

**Solução:** Verificar logs e ajustar queries se necessário

```bash
# Ver logs
tail -f logs/django.log
```

### Problema 3: Conexões com banco externo falham

**Causa:** Drivers SQLAlchemy não instalados

**Solução:** Instalar drivers específicos

```bash
# MySQL
pip install pymysql

# PostgreSQL
pip install psycopg2-binary

# SQL Server
pip install pyodbc
```

### Problema 4: Templates mostram erros

**Causa:** Sintaxe Jinja2 vs Django Templates

**Solução:** Verificar templates convertidos

```django
{# Correto em Django #}
{% url 'reports:list' %}
{% if user.is_authenticated %}
{% csrf_token %}
```

## 📈 Performance

### Otimizações implementadas

✅ Paginação de resultados  
✅ Índices no banco de dados  
✅ Cache de queries (opcional)  
✅ Static files comprimidos  

### Para melhorar ainda mais

```python
# settings.py
CACHES = {
    'default': {
        'BACKEND': 'django.core.cache.backends.locmem.LocMemCache',
        'LOCATION': 'unique-snowflake',
    }
}

# Em views.py
from django.views.decorators.cache import cache_page

@cache_page(60 * 5)  # 5 minutos
def reports_list(request):
    ...
```

## 🔒 Segurança

Após migrar, revise:

- [ ] `SECRET_KEY` em produção (não usar padrão)
- [ ] `DEBUG = False` em produção
- [ ] `ALLOWED_HOSTS` configurado
- [ ] HTTPS habilitado
- [ ] Cookies seguros (`SESSION_COOKIE_SECURE`)
- [ ] Validação de CSRF
- [ ] SQL Injection protection (já validamos SQL)

## 📝 Próximos Passos

1. Fazer backup completo do banco Flask
2. Configurar Django com os mesmos dados
3. Testar cada funcionalidade
4. Migrar usuários e relatórios
5. Desativar Flask
6. Documentar mudanças
7. Treinar usuários (se necessário)

## 🆘 Suporte

Se encontrar problemas não listados aqui:

1. Verificar [logs do Django](./logs/django.log)
2. Executar `python manage.py check`
3. Consultar seção de Troubleshooting do README.md

---

**Versão:** 1.0  
**Data:** 2026-02-12
