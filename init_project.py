#!/usr/bin/env python
"""Script para inicializar o projeto Django."""
import os
import django
import sys

# Configurar Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
sys.path.insert(0, os.path.dirname(__file__))

django.setup()

from django.core.management import execute_from_command_line

if __name__ == '__main__':
    print('🚀 Inicializando Sistema de Relatórios...\n')
    
    # Executar migrações
    print('📦 Executando migrações...')
    execute_from_command_line(['manage.py', 'migrate', '--noinput'])
    
    # Criar dados iniciais
    print('\n👤 Criando dados iniciais...')
    execute_from_command_line(['manage.py', 'init_app'])
    
    print('\n✅ Inicialização concluída com sucesso!')
    print('\n📚 Documentação disponível em:')
    print('   Django Admin: http://localhost:8000/admin/')
    print('   Aplicação: http://localhost:8000/')
