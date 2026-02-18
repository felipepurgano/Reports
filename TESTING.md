# 🧪 Guia de Testes e Verificação

Checklist completo para testar o projeto Django convertido.

---

## ✅ Testes de Instalação

- [ ] Python 3.8+ instalado: `python --version`
- [ ] pip funcionando: `pip --version`
- [ ] Git instalado (opcional): `git --version`
- [ ] Virtual env criado: `ls venv` ou `dir venv`
- [ ] Dependências instaladas: `pip list | grep Django`

## ✅ Testes de Configuração

- [ ] `manage.py` existe no diretório raiz
- [ ] `config/settings.py` configurado corretamente
- [ ] `config/urls.py` incluindo URLconf de cada app
- [ ] `config/wsgi.py` e `config/asgi.py` existem
- [ ] Template folder existe: `ls templates/`
- [ ] Static folder existe: `ls static/`

## ✅ Testes de Banco de Dados

```bash
# Verificar migrações
python manage.py showmigrations

# Aplicar migrações
python manage.py migrate

# Verificar database
python manage.py dbshell
sqlite> .tables
sqlite> .quit
```

- [ ] Migrações aplicadas sem erros
- [ ] Tabelas criadas no banco
- [ ] `users`, `auth_user`, `roles` existem
- [ ] Sem mensagens de erro

## ✅ Testes de Inicialização

```bash
# Inicializar app
python manage.py init_app
```

- [ ] Roles criadas: ADMIN, TI, USUARIO
- [ ] Usuário admin criado
- [ ] Username: `admin`
- [ ] Senha: `admin123` (altere em produção!)
- [ ] Output com sucesso

## ✅ Testes de Servidor

```bash
# Iniciar servidor
python manage.py runserver
```

- [ ] Servidor inicia sem erros
- [ ] Port 8000 disponível
- [ ] Nenhuma mensagem de erro vermelho
- [ ] Servidor escuta em todos os IPs: `Quit the server with CONTROL-C`

## ✅ Testes de Páginas Públicas

### Login
- [ ] Acessível: `http://localhost:8000/auth/login/`
- [ ] Formulário carrega
- [ ] Submit sem JavaScript funciona
- [ ] CSRF token presente
- [ ] Username/password fields existem
- [ ] Botão submit presente

## ✅ Testes de Autenticação

### Login correto
```
1. Acessar: http://localhost:8000/auth/login/
2. Username: admin
3. Senha: admin123
4. Submit
```

- [ ] Login bem-sucedido
- [ ] Redirect para dashboard
- [ ] Mensagem de sucesso exibida
- [ ] Session criada
- [ ] Cookie HTTP-only presente

### Login incorreto
```
1. Username: admin
2. Senha: senhaerrada
3. Submit
```

- [ ] Erro exibido
- [ ] Não redirects para dashboard
- [ ] Permanece na página de login

### Logout
```
1. Click "Logout" ou "Sair"
```

- [ ] Logout bem-sucedido
- [ ] Redirect para login
- [ ] Session destruída
- [ ] Cookie retirado

## ✅ Testes de Acesso Protegido

### Sem Login
```
GET http://localhost:8000/
```

- [ ] Redirect para `/auth/login/`
- [ ] Mensagem "login necessário"

### Com Usuário ADMIN
```
Login com admin / admin123
GET http://localhost:8000/
```

- [ ] Dashboard carregado
- [ ] Todas funcionalidades visíveis
- [ ] Menu completo exibido

### Com Usuário TI
```
Criar usuário TI e logar
GET http://localhost:8000/
```

- [ ] Dashboard carregado
- [ ] Menu sem "Usuários"
- [ ] Acesso a conexões e relatórios

### Com Usuário USUARIO
```
Criar usuário USUARIO e logar
GET http://localhost:8000/
```

- [ ] Dashboard carregado
- [ ] Menu sem "Conexões"
- [ ] Apenas visualizar relatórios

## ✅ Testes de Dashboard

- [ ] Página carrega rápido
- [ ] Estatísticas exibidas
- [ ] Sidebar visível
- [ ] Topbar mostra username
- [ ] Badge de ROLE exibida
- [ ] Responsivo em mobile

## ✅ Testes de Relatórios

### Listar
```
GET /reports/
```

- [ ] Página carrega
- [ ] Tabela vazia (se nenhum relatório)
- [ ] Botão "Novo Relatório" presente
- [ ] Com permissão TI (ADMIN)

### Criar (ADMIN/TI)
```
GET /reports/novo/
```

- [ ] Form carrega
- [ ] Campos: Name, Connection, SQL Query, Format
- [ ] Dropdown de conexões funciona
- [ ] TextArea para SQL grande o suficiente

### Criar: Validação
```
1. Nome vazio → Erro
2. SQL inválido → Erro ao salvar
3. SQL com DELETE → Erro "Comando proibido"
4. SQL com múltiplos ; → Erro
```

- [ ] Validações funcionam
- [ ] Mensagens de erro claras
- [ ] SQL protegido contra DELETE/DROP/INSERT

### Criar: Sucesso
```
1. Nome: "Teste Relatório"
2. Connection: SQLite (se existir)
3. SQL: SELECT * FROM users LIMIT 10
4. Format: .xlsx
5. Submit
```

- [ ] Relatório criado
- [ ] Redirect para lista
- [ ] Mensagem de sucesso
- [ ] Novo relatório aparece na lista

### Visualizar
```
GET /reports/<id>/
```

- [ ] Tabela com dados carrega
- [ ] Paginação funciona (página 2, etc)
- [ ] Filtros por data funcionam
- [ ] Botões de exportação presente

### Exportar Excel
```
GET /reports/<id>/excel/
```

- [ ] Download iniciado
- [ ] Arquivo ".xlsx" gerado
- [ ] Dados corretos no Excel

### Exportar CSV
```
GET /reports/<id>/csv/
```

- [ ] Download iniciado
- [ ] Arquivo ".csv" gerado
- [ ] Dados em formato CSV

## ✅ Testes de Conexões (ADMIN/TI)

### Listar
```
GET /admin-panel/connections/
```

- [ ] Página carrega
- [ ] Tabela de conexões exibida
- [ ] Botão "Nova Conexão" presente

### Criar
```
GET /admin-panel/connections/create/
```

- [ ] Form carrega
- [ ] Campos: Name, Type, Host, Port, Database, User, Password
- [ ] Dropdown de tipo DB: sqlite, mysql, postgres, sqlserver

### Criar: SQLite
```
1. Name: SQLite Local
2. Type: sqlite
3. Database: /path/to/db.sqlite3
4. Submit
```

- [ ] Conexão criada
- [ ] Redirect para lista
- [ ] Conexão aparece na lista

### Editar
```
GET /admin-panel/connections/<id>/edit/
```

- [ ] Form pré-preenchido
- [ ] Valores corretos
- [ ] Se alterar e submeter → sucesso

### Deletar
```
GET /admin-panel/connections/<id>/delete/
```

- [ ] Página de confirmação
- [ ] Menção ao nome da conexão
- [ ] Botão confirmar/cancelar

## ✅ Testes de Admin Django

### Acessar
```
GET /admin/
```

- [ ] Login requerido
- [ ] Interface Django Admin carrega
- [ ] Usuário é superuser

### Gerenciar Usuários
```
/admin/auth/user/
```

- [ ] Lista de usuários
- [ ] Criar novo
- [ ] Editar existente
- [ ] Deletar (cuidado!)

### Gerenciar Roles
```
/admin/auth/role/
```

- [ ] Lista de roles
- [ ] ADMIN, TI, USUARIO presentes

### Gerenciar Relatórios
```
/admin/reports/report/
```

- [ ] Lista de relatórios
- [ ] Filtros funcionam
- [ ] Busca por nome

## ✅ Testes de Segurança

### CSRF Token
```
1. Acessar form
2. Inspecionar código
3. Procurar por: {% csrf_token %}
```

- [ ] Token presente
- [ ] Token aleatório
- [ ] Token válido

### SQL Injection
```
1. Teste: "'; DROP TABLE users; --"
```

- [ ] Erro: "Comando proibido: DROP"
- [ ] SQL não executado
- [ ] Banco protegido

### XSS
```
1. Nome de conexão: <script>alert('xss')</script>
2. Salvar
3. Listar conexões
```

- [ ] Script não executado
- [ ] HTML escapado
- [ ] Exibido como texto

### Authentication
```
1. Modificar session cookie
2. Fazer requisição
```

- [ ] Erro de autenticação
- [ ] Redirect para login
- [ ] Sem acesso

## ✅ Testes de Performance

```bash
# Teste de velocidade
python manage.py shell
>>> import time
>>> start = time.time()
>>> from apps.reports.models import Report
>>> Report.objects.all()
>>> print(time.time() - start)
```

- [ ] Query rápida < 100ms
- [ ] Sem N+1 queries
- [ ] Índices funcionando

## ✅ Testes de Responsiveness

### Desktop (1920x1080)
- [ ] Layout completo
- [ ] Sidebar visível
- [ ] Tabelas legíveis

### Tablet (768px)
- [ ] Layout adaptado
- [ ] Sidebar collapse/menu
- [ ] Tabelas responsivas

### Mobile (375px)
- [ ] Totalmente responsivo
- [ ] Touch-friendly buttons
- [ ] Sem scroll horizontal

## ✅ Testes de Navegação

- [ ] Breadcrumbs funcionam
- [ ] Links internos corretos
- [ ] Botão back funciona
- [ ] Logo volta para home
- [ ] Todas links de sidebar funcionam

## ✅ Testes de Mensagens

### Flash/Dialog mensagens
```
1. Criar algo
2. Ver mensagem de sucesso
3. Erro em form
4. Ver erro inline
```

- [ ] Mensagens de sucesso aparecem (verde)
- [ ] Mensagens de erro aparecem (vermelho)
- [ ] Mensagens dismiss-ível
- [ ] Não ficam eternamente

## ✅ Testes de Erro

### 404 Not Found
```
GET /pagina-inexistente/
```

- [ ] Página 404 customizada exibida
- [ ] Link para home presente

### 403 Forbidden
```
Login como USUARIO e try DELETE em conexão
```

- [ ] Página 403 exibida
- [ ] Mensagem clara de permissão negada

### 500 Internal Error
```
Simule erro (ex: banco offline)
```

- [ ] Página 500 customizada
- [ ] Informação útil
- [ ] Sem stack trace em produção

## ✅ Testes de Integrações de DB

### MySQL
```
1. Criar conexão MySQL
2. Criar relatório
3. Executar query
```

- [ ] Conexão funciona
- [ ] Query executa
- [ ] Dados retornam

### PostgreSQL
```
Idem MySQL para PostgreSQL
```

- [ ] Conexão funciona
- [ ] Query executa
- [ ] Dados retornam

### SQL Server
```
Idem MySQL para SQL Server
```

- [ ] Conexão funciona
- [ ] Query executa
- [ ] Dados retornam

## ✅ Testes de Compatibilidade

### Browsers
- [ ] Chrome/Edge latest
- [ ] Firefox latest
- [ ] Safari (Mac)

### Engines
- [ ] SQLite
- [ ] MySQL 5.7+
- [ ] PostgreSQL 10+
- [ ] SQL Server 2016+

---

## 🚀 Teste Completo (Happy Path)

```bash
# 1. Limpar
python manage.py flush --noinput

# 2. Migrar
python manage.py migrate

# 3. Inicializar
python manage.py init_app

# 4. Criar dados de teste
python manage.py shell
>>> from apps.admin.models import Connection
>>> from apps.reports.models import Report
>>> from apps.auth.models import Role
>>> from django.contrib.auth.models import User
>>>
>>> # Criar conexão SQLite
>>> conn = Connection.objects.create(
...     name="Test DB",
...     db_type="sqlite",
...     database=":memory:"
... )
>>> 
>>> # Criar relatório
>>> report = Report.objects.create(
...     name="Test Report",
...     connection=conn,
...     sql_query="SELECT 1 as id, 'test' as name",
...     output_format="xlsx"
... )
>>> exit()

# 5. Iniciar servidor
python manage.py runserver

# 6. Testes manuais
# - Acessar http://localhost:8000/auth/login/
# - Login: admin / admin123
# - Visualizar dashboard
# - Ver relatório na lista
# - Visualizar relatório
# - Exportar para Excel
```

---

## 📝 Registro de Testes

| Data | Teste | Status | Notas |
|------|-------|--------|-------|
| 2026-02-12 | Setup Inicial | ✅ | - |
| | Autenticação | ⏳ | Teste manual |
| | Relatórios | ⏳ | Teste manual |
| | Admin | ⏳ | Teste manual |

---

## 🐛 Problemas Encontrados

### Problema 1: [Descrição]
- **Erro:** 
- **Solução:** 
- **Status:** 

---

## ✅ Conclusão

- [ ] Todos testes passando
- [ ] Zero erros críticos
- [ ] Performance aceitável
- [ ] Segurança validada
- [ ] Pronto para produção

---

**Teste executado em:** _______________  
**Por:** _______________  
**Resultado:** ✅ PASSOU  

---

*Versão: 1.0*  
*Atualizado: 2026-02-12*
