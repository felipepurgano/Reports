# API e URLs - Sistema de Relatórios

Guia completo de as URLs/endpoints disponíveis no sistema.

## 🔐 Autenticação

### Log in
```
GET/POST /auth/login/
```
- **Método:** GET (formulário) / POST (submissão)
- **Autenticação:** Não requerida
- **Response:** Template login.html ou redirect para dashboard

### Log out
```
GET /auth/logout/
```
- **Método:** GET
- **Autenticação:** Requerida
- **Response:** Redirect para login

---

## 🏠 Páginas Principais

### Dashboard
```
GET /
```
- **URL:** http://localhost:8000/
- **Autenticação:** Requerida
- **Permissões:** Qualquer usuário autenticado
- **Response:** Dashboard com estatísticas

---

## 📊 Relatórios

### Listar Relatórios
```
GET /reports/
```
- **Autenticação:** Requerida
- **Permissões:** Qualquer usuário
- **Response:** Lista de relatórios com opções de ação

### Visualizar Relatório
```
GET /reports/<id>/
```
- **Autenticação:** Requerida
- **Permissões:** Qualquer usuário
- **GET Parameters:**
  - `page` (int): Número da página [default: 1]
  - `per_page` (int): Itens por página [default: 25]
  - `data_inicio` (date): Filtro data inicial
  - `data_fim` (date): Filtro data final
- **Response:** Template com tabela de dados

### Criar Relatório
```
GET/POST /reports/novo/
```
- **Autenticação:** Requerida
- **Permissões:** ADMIN, TI
- **POST Data:**
  ```json
  {
    "name": "Nome do Relatório",
    "connection": 1,
    "sql_query": "SELECT * FROM tabela",
    "output_format": "xlsx"
  }
  ```
- **Response:** Form ou redirect para lista

### Editar Relatório
```
GET/POST /reports/<id>/editar/
```
- **Autenticação:** Requerida
- **Permissões:** ADMIN, TI
- **Response:** Form pré-preenchido ou atualização

### Exportar para Excel
```
GET /reports/<id>/excel/
```
- **Autenticação:** Requerida
- **Permissões:** Qualquer usuário
- **Response:** Download arquivo .xlsx

### Exportar para CSV
```
GET /reports/<id>/csv/
```
- **Autenticação:** Requerida
- **Permissões:** Qualquer usuário
- **Response:** Download arquivo .csv

### Testar SQL
```
POST /reports/test-sql/
```
- **Autenticação:** Requerida
- **Permissões:** ADMIN, TI
- **POST Data:**
  ```json
  {
    "sql_query": "SELECT * FROM tabela",
    "connection_id": 1
  }
  ```
- **Response:** JSON
  ```json
  {
    "status": "success|error",
    "message": "SQL válido."
  }
  ```

---

## 🔌 Conexões (Admin)

### Listar Conexões
```
GET /admin-panel/connections/
```
- **Autenticação:** Requerida
- **Permissões:** ADMIN, TI
- **Response:** Lista de conexões

### Criar Conexão
```
GET/POST /admin-panel/connections/create/
```
- **Autenticação:** Requerida
- **Permissões:** ADMIN, TI
- **POST Data:**
  ```json
  {
    "name": "DB Produção",
    "db_type": "mysql",
    "host": "localhost",
    "port": "3306",
    "database": "relatorios",
    "username": "usuario",
    "password": "senha"
  }
  ```
- **Valores db_type:** sqlite, mysql, postgres, sqlserver

### Editar Conexão
```
GET/POST /admin-panel/connections/<id>/edit/
```
- **Autenticação:** Requerida
- **Permissões:** ADMIN, TI
- **Response:** Form pré-preenchido

### Deletar Conexão
```
GET/POST /admin-panel/connections/<id>/delete/
```
- **Autenticação:** Requerida
- **Permissões:** ADMIN, TI
- **Response:** Confirmação de deleção

---

## 👤 Usuários (Admin)

### Django Admin
```
GET/POST /admin/
```
- **Autenticação:** Requerida
- **Permissões:** Superuser (staff)
- **Funções:**
  - Gerenciar usuários
  - Gerenciar roles/papéis
  - Gerenciar relatórios
  - Gerenciar conexões

---

## 🔐 Permissões por Papel

| Funcionalidade | ADMIN | TI | USUARIO |
|---|---|---|---|
| Visualizar Relatórios | ✅ | ✅ | ✅ |
| Criar Relatórios | ✅ | ✅ | ❌ |
| Editar Relatórios | ✅ | ✅ | ❌ |
| Deletar Relatórios | ✅ | ❌ | ❌ |
| Exportar Relatórios | ✅ | ✅ | ✅ |
| Gerenciar Conexões | ✅ | ✅ | ❌ |
| Gerenciar Usuários | ✅ | ❌ | ❌ |
| Admin Django | ✅ | ❌ | ❌ |

---

## 📋 Status HTTP

| Código | Significado |
|---|---|
| 200 | OK - Requisição bem-sucedida |
| 201 | Created - Recuso criado |
| 302 | Redirect - Redirecionamento |
| 400 | Bad Request - Dados inválidos |
| 401 | Unauthorized - Login necessário |
| 403 | Forbidden - Sem permissão |
| 404 | Not Found - Recurso não encontrado |
| 500 | Internal Server Error - Erro no servidor |

---

## 🔄 Fluxos Principais

### Fluxo 1: Criar e Executar um Relatório

```
1. GET /reports/novo/          → Form em branco
2. POST /reports/novo/         → Validar SQL e criar
3. Redirect /reports/<id>/     → Ver relatório
4. GET /reports/<id>/          → Exibir com paginação
5. GET /reports/<id>/excel/    → Download Excel
```

### Fluxo 2: Gerenciar Conexões

```
1. GET /admin-panel/connections/       → Lista
2. GET /admin-panel/connections/create/  → Form novo
3. POST /admin-panel/connections/create/ → Criar conexão
4. GET /admin-panel/connections/<id>/edit/ → Editar
5. GET /admin-panel/connections/<id>/delete/ → Deletar
```

### Fluxo 3: Visualizar com Filtros

```
GET /reports/<id>/?page=2&per_page=50&data_inicio=2026-01-01&data_fim=2026-02-12
```

---

## 🧪 Exemplos com cURL

### Fazer Login
```bash
curl -X POST http://localhost:8000/auth/login/ \
  -d "username=admin&password=admin123" \
  -c cookies.txt
```

### Testar SQL
```bash
curl -X POST http://localhost:8000/reports/test-sql/ \
  -d "sql_query=SELECT * FROM users" \
  -d "connection_id=1" \
  -b cookies.txt
```

### Exportar Relatório
```bash
curl -X GET http://localhost:8000/reports/1/excel/ \
  -b cookies.txt \
  -o relatorio.xlsx
```

---

## 📱 Formatos de Resposta

### JSON (API interna)
```json
{
  "status": "success",
  "message": "SQL válido.",
  "data": {}
}
```

### HTML (Pages/Templates)
```html
<!DOCTYPE html>
<html>
<head><title>Sistema de Relatórios</title></head>
<body>...</body>
</html>
```

### Arquivos (Downloads)
```
Content-Type: application/vnd.openxmlformats-officedocument.spreadsheetml.sheet
Content-Disposition: attachment; filename="relatorio.xlsx"
```

---

## 🔐 Headers Importantes

| Header | Valor | Descrição |
|---|---|---|
| Content-Type | application/x-www-form-urlencoded | Formulários |
| X-CSRFToken | {token} | Proteção CSRF |
| Accept | application/json | Solicitar JSON |
| Authorization | Bearer {token} | (Futuro: API Token) |

---

## 📞 Tratamento de Erros

### Erro de Validação SQL
```json
{
  "status": "error",
  "message": "Comando proibido detectado: DELETE"
}
```

### Erro de Permissão
```
HTTP 403 Forbidden
Você não tem permissão para acessar esta página.
```

### Erro de Autenticação
```
HTTP 302 Redirect
Location: /auth/login/?next=/reports/novo/
```

---

**Versão:** 1.0  
**Última atualização:** 2026-02-12
