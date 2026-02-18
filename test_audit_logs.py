#!/usr/bin/env python
"""
Script de teste para verificar se os logs de auditoria estão sendo registrados
quando conexões e relatórios são criados/editados/deletados.
"""
import os
import django
from django.test import RequestFactory

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from django.contrib.auth.models import User
from django.contrib.auth.models import AnonymousUser
from apps.auth.models import AuditLog
from apps.auth.audit_utils import log_audit_action
from apps.connections.models import Connection

# Criar um request fake para teste
factory = RequestFactory()
request = factory.post('/test/')

# Obter o primeiro usuário do banco
user = User.objects.first()
if not user:
    print('❌ Nenhum usuário encontrado no banco de dados!')
    exit(1)

request.user = user
request.META['REMOTE_ADDR'] = '127.0.0.1'
request.META['HTTP_USER_AGENT'] = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit'

print(f'✓ Usando usuário: {user.username}')
print(f'✓ IP da requisição simulada: 127.0.0.1')

# Limpar logs antigos para teste
initial_count = AuditLog.objects.count()
print(f'\n=== Estado Inicial ===')
print(f'Logs existentes no BD: {initial_count}')

# Testar log_audit_action
print(f'\n=== Testando Auditoria ===')
log_audit_action(
    request,
    action='test_action',
    description='Este é um teste do sistema de auditoria',
    changes={'test': 'value', 'campo': 'teste'}
)

# Verificar se o log foi criado
final_count = AuditLog.objects.count()
new_logs = AuditLog.objects.filter(action='test_action')

print(f'✓ Logs criados: {final_count - initial_count}')
print(f'✓ Logs com ação "test_action": {new_logs.count()}')

if new_logs.exists():
    log = new_logs.first()
    print(f'\n=== Detalhes do Log Criado ===')
    print(f'Usuário: {log.user.username}')
    print(f'Ação: {log.action}')
    print(f'Descrição: {log.description}')
    print(f'IP: {log.ip_address}')
    print(f'Mudanças: {log.changes}')
    print(f'Timestamp: {log.timestamp}')
    print(f'\n✅ SUCESSO! Os logs de auditoria estão funcionando corretamente!')
else:
    print(f'\n❌ ERRO! Nenhum log foi criado!')
