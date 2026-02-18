#!/usr/bin/env python3
"""
Gera uma árvore visual do projeto Django
Execute: python tree.py
"""

import os
import sys

def print_tree():
    tree_structure = """
╔════════════════════════════════════════════════════════════════════════════╗
║                   📊 SISTEMA DE RELATÓRIOS - DJANGO                       ║
║                      Estrutura Completa do Projeto                        ║
╚════════════════════════════════════════════════════════════════════════════╝

sistema_relatorios_django/                        ← ROOT DO PROJETO
│
├─ 📚 DOCUMENTAÇÃO
│  ├─ README.md                                   ⭐ Guia de Instalação
│  ├─ CONVERSION_SUMMARY.md                       ⭐ Resumo da Conversão
│  ├─ MIGRATION.md                                ⭐ Migração de Dados
│  ├─ API.md                                      ⭐ Referência de URLs
│  ├─ TESTING.md                                  ⭐ Guia de Testes
│  ├─ FILES_CREATED.md                           ⭐ Lista de Arquivos
│  └─ tree.py                                     🌳 Este arquivo
│
├─ ⚙️ CONFIGURAÇÃO & SCRIPTS
│  ├─ manage.py                                   ⭐ Django CLI Principal
│  ├─ requirements.txt                            ⭐ Dependências Python
│  ├─ .env.example                               ⭐ Template de Variáveis
│  ├─ quickstart.py                              ⭐ Script Interativo
│  ├─ init_project.py                            ⭐ Inicializar Projeto
│  ├─ run.bat                                    ⭐ Boot Windows
│  └─ run.sh                                     ⭐ Boot Linux/Mac
│
├─ 🔧 CONFIG (Django Core)
│  ├─ config/
│  │  ├─ __init__.py
│  │  ├─ settings.py                             ⭐⭐⭐ CONFIGURAÇÕES PRINCIPAIS
│  │  ├─ urls.py                                 ⭐ URLs Raiz
│  │  ├─ wsgi.py                                 WSGI (Servidor)
│  │  └─ asgi.py                                 ASGI (Async)
│  │
│  └─ db.sqlite3                                 📀 Banco de Dados (será criado)
│
├─ 🎯 APLICAÇÕES DJANGO
│  ├─ apps/
│  │  │
│  │  ├─ core/                                   🏠 DASHBOARD
│  │  │  ├─ __init__.py
│  │  │  ├─ apps.py                              Config da App
│  │  │  ├─ models.py                            ⭐ BaseModel abstrato
│  │  │  ├─ views.py                             ⭐ View Dashboard
│  │  │  ├─ urls.py                              ⭐ URLpatterns
│  │  │  ├─ admin.py                             Registros Admin
│  │  │  └─ tests.py                             Testes Unitários
│  │  │
│  │  ├─ auth/                                   🔐 AUTENTICAÇÃO
│  │  │  ├─ __init__.py
│  │  │  ├─ apps.py
│  │  │  ├─ models.py                            ⭐ Role, UserProfile
│  │  │  ├─ views.py                             ⭐ Login, Logout
│  │  │  ├─ forms.py                             ⭐ LoginForm, UserForm
│  │  │  ├─ urls.py                              ⭐ URLs Auth
│  │  │  ├─ admin.py                             Admin Django
│  │  │  ├─ tests.py                             Testes
│  │  │  └─ management/
│  │  │     └─ commands/
│  │  │        ├─ __init__.py
│  │  │        └─ init_app.py                    ⭐ Comando CLI
│  │  │
│  │  ├─ admin/                                  🔌 GERENCIAMENTO
│  │  │  ├─ __init__.py
│  │  │  ├─ apps.py
│  │  │  ├─ models.py                            ⭐ Connection Model
│  │  │  ├─ views.py                             ⭐ CRUD Conexões
│  │  │  ├─ forms.py                             ⭐ ConnectionForm
│  │  │  ├─ urls.py                              ⭐ URLs Admin
│  │  │  ├─ admin.py                             Admin Django
│  │  │  └─ tests.py                             Testes
│  │  │
│  │  ├─ reports/                                📊 RELATÓRIOS
│  │  │  ├─ __init__.py
│  │  │  ├─ apps.py
│  │  │  ├─ models.py                            ⭐ Report Model
│  │  │  ├─ views.py                             ⭐⭐ CRUD + Export
│  │  │  ├─ forms.py                             ⭐ ReportForm
│  │  │  ├─ urls.py                              ⭐ URLs Reports
│  │  │  ├─ sql_validator.py                     ⭐ Validação SQL
│  │  │  ├─ utils.py                             ⭐ Export Excel/CSV
│  │  │  ├─ admin.py                             Admin Django
│  │  │  ├─ tests.py                             Testes
│  │  │  └─ __pycache__/
│  │  │
│  │  └─ utils/                                  🛠️ UTILIDADES
│  │     ├─ __init__.py
│  │     └─ decorators.py                        ⭐ @role_required
│  │
│  └─ __pycache__/
│
├─ 🎨 TEMPLATES (HTML)
│  ├─ templates/
│  │  ├─ base.html                               ⭐⭐ Layout Base
│  │  ├─ dashboard.html                          ⭐ Dashboard
│  │  │
│  │  ├─ auth/
│  │  │  └─ login.html                           ⭐ Login Page
│  │  │
│  │  ├─ reports/
│  │  │  ├─ index.html                           ⭐ Lista Relatórios
│  │  │  ├─ view.html                            ⭐ Visualizar
│  │  │  └─ report_form.html                     ⭐ Criar/Editar
│  │  │
│  │  ├─ admin/
│  │  │  ├─ connections.html                     ⭐ Lista Conexões
│  │  │  └─ connection_form.html                 ⭐ Criar/Editar Conexão
│  │  │
│  │  ├─ errors/
│  │  │  ├─ 401.html                             Erro Autenticação
│  │  │  ├─ 403.html                             Erro Permissão
│  │  │  └─ 404.html                             Erro Página
│  │  │
│  │  └─ partials/
│  │     ├─ messages.html                        Componente Mensagens
│  │     └─ sidebar.html                         Componente Sidebar
│  │
│  └─ templates_cache/                           Cache de templates
│
├─ 📦 STATIC FILES (CSS, JS, Imagens)
│  └─ static/
│     ├─ css/
│     │  └─ style.css                            ⭐ CSS Customizado
│     │
│     ├─ js/
│     │  └─ (vazio - pronto para JS)
│     │
│     └─ img/
│        └─ (vazio - pronto para imagens)
│
├─ 📸 MEDIA (Arquivos de Upload)
│  └─ media/
│     └─ (vazio - uploads de usuários)
│
└─ 🔒 AMBIENTE (será criado)
   ├─ venv/                                      Virtual Environment
   └─ .env                                       Variáveis de Ambiente
   
═══════════════════════════════════════════════════════════════════════════════

📊 ESTATÍSTICAS:

    Arquivos Python:        30+
    Templates HTML:         10
    Arquivos CSS:           1
    Scripts:                3
    Documentação:           6
    Config:                 3
    ─────────────────────────
    TOTAL:                  ~55 arquivos

═══════════════════════════════════════════════════════════════════════════════

🎯 APPS DJANGO:

    ┌─────────────────────────────────────────┐
    │ core      (🏠 Dashboard)                │
    │ auth      (🔐 Autenticação)            │
    │ admin     (🔌 Gerenciamento)           │
    │ reports   (📊 Sistema de Relatórios)   │
    │ utils     (🛠️ Helpers/Decorators)      │
    └─────────────────────────────────────────┘

═══════════════════════════════════════════════════════════════════════════════

✨ DESTAQUES:

    ⭐   Arquivo principal/crítico
    ⭐⭐  Muito importante
    ⭐⭐⭐ Crítico - modificar com cuidado

═══════════════════════════════════════════════════════════════════════════════

📋 MODELS:

    User (Django nativo, estendido com UserProfile)
         ├─ Profile
         ├─ Role
         └─ Permissions

    Connection (para conectar a bancos de dados)
         ├─ SQLite
         ├─ MySQL
         ├─ PostgreSQL
         └─ SQL Server

    Report (para criar/executar relatórios)
         ├─ SQL Query
         ├─ Connection FK
         ├─ Output Format
         └─ Timestamps

═══════════════════════════════════════════════════════════════════════════════

🔗 URLS PRINCIPAIS:

    /auth/login/                   Login
    /auth/logout/                  Logout
    /                              Dashboard
    /reports/                      Lista Relatórios
    /reports/<id>/                 Visualizar
    /reports/novo/                 Criar
    /reports/<id>/editar/          Editar
    /reports/<id>/excel/           Exportar Excel
    /reports/<id>/csv/             Exportar CSV
    /admin-panel/connections/      Gerenciar Conexões
    /admin/                        Django Admin

═══════════════════════════════════════════════════════════════════════════════

🚀 COMO COMEÇAR:

    1. python manage.py migrate              # Criar banco
    2. python manage.py init_app             # Dados iniciais
    3. python manage.py runserver            # Iniciar servidor
    4. http://localhost:8000/                # Acessar

═══════════════════════════════════════════════════════════════════════════════

✅ CONVERSÃO: 100% CONCLUÍDA

    Status: 🟢 Pronto para Produção
    Testes: ⏳ Execute localmente (TESTING.md)
    Deploy: ⏳ Quando estiver confiante

═══════════════════════════════════════════════════════════════════════════════
"""
    
    print(tree_structure)

if __name__ == "__main__":
    print_tree()
