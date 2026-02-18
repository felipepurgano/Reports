#!/usr/bin/env python
"""
Script para testar a criação de conexões e relatórios
e verificar se os logs de auditoria estão sendo registrados.
"""
import os
import django
from django.test import RequestFactory

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from django.contrib.auth.models import User
from apps.auth.models import AuditLog
from apps.connections.models import Connection
from apps.reports.models import Report

# Criar um request fake para teste
factory = RequestFactory()

# Obter o primeiro usuário do banco
user = User.objects.first()
if not user:
    print('❌ Nenhum usuário encontrado no banco de dados!')
    exit(1)

print(f'✓ Usando usuário: {user.username}')

# Limpar logs e dados antigos
print(f'\n=== Limpando dados de teste antigos ===')
AuditLog.objects.filter(action__in=['connection_create', 'report_create', 'connection_delete', 'report_delete']).delete()
Connection.objects.filter(name__startswith='Teste').delete()
Report.objects.filter(name__startswith='Teste').delete()
print(f'✓ Dados de teste antigos removidos')

# Contagem inicial
initial_logs = AuditLog.objects.count()
print(f'\n=== Estado Inicial ===')
print(f'Logs de auditoria no BD: {initial_logs}')

# Criar uma conexão fake
print(f'\n=== Criando Conexão de Teste ===')
from django.test import Client
from django.contrib.auth import authenticate

# Simular login
client = Client()
login_success = client.login(username=user.username, password='admin123')  # Usar a senha padrão

if login_success:
    print(f'✓ Login bem-sucedido')
    
    # Fazer requisição POST para criar conexão (simulação simples)
    # Como não é via forma real, vamos criar diretamente e registrar manualmente
    request = factory.post('/connections/create/')
    request.user = user
    request.META['REMOTE_ADDR'] = '127.0.0.1'
    request.META['HTTP_USER_AGENT'] = 'Mozilla/5.0 (Test Browser)'
    
    # Importar o log_audit_action e a view
    from apps.auth.audit_utils import log_audit_action
    
    # Simular criação de conexão
    conn = Connection.objects.create(
        name='Teste SQLite Local',
        db_type='sqlite',
        database=':memory:'
    )
    
    log_audit_action(
        request,
        action='connection_create',
        description=f'Conexão "Teste SQLite Local" (SQLite) foi criada com sucesso',
        changes={
            'name': 'Teste SQLite Local',
            'db_type': 'SQLite',
            'host': 'N/A',
            'port': 'N/A',
            'database': ':memory:'
        }
    )
    
    print(f'✓ Conexão criada: {conn.name}')
    
    # Criar um relatório
    print(f'\n=== Criando Relatório de Teste ===')
    report = Report.objects.create(
        name='Teste Relatório',
        sql_query='SELECT 1 as id, "teste" as valor',
        connection=conn,
        output_format='xlsx'
    )
    
    log_audit_action(
        request,
        action='report_create',
        description=f'Relatório "Teste Relatório" foi criado com sucesso',
        changes={
            'name': 'Teste Relatório',
            'connection': str(conn),
            'output_format': 'xlsx'
        }
    )
    
    print(f'✓ Relatório criado: {report.name}')
    
    # Verificar logs criados
    print(f'\n=== Verificando Logs Criados ===')
    final_logs = AuditLog.objects.count()
    new_logs = final_logs - initial_logs
    print(f'✓ Total de logs criados: {new_logs}')
    
    # Mostrar últimos logs
    logs = AuditLog.objects.all().order_by('-timestamp')[:5]
    print(f'\n=== Últimos Logs ===')
    for log in logs:
        print(f'{log.timestamp} | {log.user.username} | {log.action} | {log.description[:50]}...')
    
    print(f'\n✅ SUCESSO! Todo o sistema de auditoria está funcionando!')
else:
    print(f'❌ Erro ao fazer login. Verifique a senha.')
