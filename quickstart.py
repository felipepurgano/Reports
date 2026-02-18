#!/usr/bin/env python
"""
Quick Start - Sistema de Relatórios Django
Execute este script para uma visão rápida do projeto
"""

import os
import sys

def print_header(text):
    print("\n" + "="*60)
    print(f"  {text}")
    print("="*60)

def print_section(title, items):
    print(f"\n{title}:")
    for item in items:
        print(f"  ✓ {item}")

def main():
    print_header("🚀 SISTEMA DE RELATÓRIOS - DJANGO")
    
    print("\n📍 Você está em:")
    print(f"   {os.getcwd()}")
    
    print_header("⚡ INÍCIO RÁPIDO (3 minutos)")
    
    print("\n1️⃣ INSTALAR\n")
    print("   # Criar ambiente virtual")
    print("   python -m venv venv")
    print("   source venv/bin/activate  # Linux/Mac")
    print("   venv\\Scripts\\activate    # Windows")
    print("\n   # Instalar dependências")
    print("   pip install -r requirements.txt")
    
    print("\n2️⃣ CONFIGURAR\n")
    print("   # Migrar banco de dados")
    print("   python manage.py migrate")
    print("\n   # Criar dados iniciais")
    print("   python manage.py init_app")
    
    print("\n3️⃣ EXECUTAR\n")
    print("   # Iniciar servidor de desenvolvimento")
    print("   python manage.py runserver")
    print("\n   # Acessar em seu navegador:")
    print("   🌐 http://localhost:8000/")
    print("   📊 Admin: http://localhost:8000/admin/")
    
    print_header("🔐 LOGIN INICIAL")
    print("\n   Usuário: admin")
    print("   Senha:   admin123")
    print("\n   ⚠️  ALTERE A SENHA EM PRODUÇÃO!")
    
    print_header("📚 DOCUMENTAÇÃO")
    
    docs = {
        "README.md": "Guia completo de instalação",
        "CONVERSION_SUMMARY.md": "O que foi convertido do Flask",
        "MIGRATION.md": "Como migrar dados do Flask",
        "API.md": "Referência de URLs e endpoints",
        "TESTING.md": "Guia de testes e verificação",
    }
    
    for file, desc in docs.items():
        print(f"   📖 {file:<25} - {desc}")
    
    print_header("🎯 FUNCIONALIDADES")
    
    features = [
        "Autenticação com controle de acesso por Role",
        "Dashboard com estatísticas",
        "Criar/editar/visualizar relatórios",
        "Gerenciar conexões de banco de dados",
        "Executar SQL com validação de segurança",
        "Exportar para Excel e CSV",
        "Visualizar com paginação e filtros",
        "Admin interface do Django",
    ]
    print_section("Implementado", features)
    
    print_header("📁 ESTRUTURA DO PROJETO")
    
    structure = """
    sistema_relatorios_django/
    ├── manage.py               # Gerenciador Django
    ├── requirements.txt        # Dependências
    ├── README.md              # Guia principal
    ├── MIGRATION.md           # Migração de dados
    ├── API.md                 # Referência de URLs
    ├── TESTING.md             # Guia de testes
    ├── CONVERSION_SUMMARY.md  # Resumo da conversão
    │
    ├── config/                # Configuração Django
    │   ├── settings.py       # Variáveis de ambiente
    │   └── urls.py           # URLconfig
    │
    ├── apps/                  # Aplicações Django
    │   ├── core/             # Dashboard
    │   ├── auth/             # Autenticação & Roles
    │   ├── admin/            # Gerenciamento
    │   ├── reports/          # Sistema de Relatórios
    │   └── utils/            # Decoradores & helpers
    │
    ├── templates/             # HTML Templates
    ├── static/               # CSS, JS, imagens
    └── media/                # Uploads de usuários
    """
    print(structure)
    
    print_header("🔌 BANCOS DE DADOS SUPORTADOS")
    
    databases = [
        "SQLite (padrão, sem configuração)",
        "MySQL 5.7+",
        "PostgreSQL 10+",
        "SQL Server 2016+",
    ]
    print_section("Suportados", databases)
    
    print_header("⚙️ COMANDOS ÚTEIS")
    
    commands = {
        "python manage.py migrate": "Aplicar migrações do BD",
        "python manage.py createsuperuser": "Criar superuser",
        "python manage.py init_app": "Inicializar dados",
        "python manage.py shell": "Shell Python iterativo",
        "python manage.py test": "Executar testes",
        "python manage.py collectstatic": "Coletar arquivos estáticos",
        "python manage.py runserver": "Iniciar servidor",
    }
    
    for cmd, desc in commands.items():
        print(f"   {cmd:<35} # {desc}")
    
    print_header("🔐 CONTROLE DE ACESSO (Roles)")
    
    roles = {
        "ADMIN": [
            "Criar/editar/deletar usuários",
            "Gerenciar conexões de BD",
            "Criar/editar/deletar relatórios",
            "Acessar Django Admin",
        ],
        "TI": [
            "Gerenciar conexões de BD",
            "Criar/editar relatórios",
            "Executar relatórios",
        ],
        "USUARIO": [
            "Visualizar e exportar relatórios",
        ],
    }
    
    for role, permissions in roles.items():
        print(f"\n✓ {role}:")
        for perm in permissions:
            print(f"    - {perm}")
    
    print_header("🚀 PRÓXIMOS PASSOS")
    
    next_steps = [
        "1. Leia README.md para instruções detalhadas",
        "2. Execute o script de início rápido acima",
        "3. Teste a aplicação localmente",
        "4. Migre dados do Flask se necessário (MIGRATION.md)",
        "5. Configure para produção (settings.py)",
        "6. Faça deploy (Docker, Heroku, servidor próprio)",
    ]
    print_section("Para começar", next_steps)
    
    print_header("💡 DICAS")
    
    tips = [
        "Use `.env` para variáveis de ambiente (segredo, DEBUG)",
        "Em produção, suba com Gunicorn + Nginx",
        "Configure HTTPS/SSL em produção",
        "Mantenha backups do banco de dados",
        "Revise logs regularmente",
        "Use Django Admin para gerenciamento",
    ]
    print_section("Boas práticas", tips)
    
    print_header("❓ PRECISA DE AJUDA?")
    
    help_info = [
        "📖 Documentação Django: https://docs.djangoproject.com/",
        "🐛 Reportar bugs: Consulte logs em logs/django.log",
        "❓ FAQ: Veja seção de Troubleshooting no README.md",
    ]
    print_section("Recursos", help_info)
    
    print_header("✅ STATUS")
    
    print("\n   Conversão: ✅ Completa")
    print("   Testes:    ⏳ Execute localmente")
    print("   Deploy:    ⏳ Quando estiver pronto")
    print("   Status:    🟢 Pronto para usar\n")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n👋 Até logo!")
        sys.exit(0)
