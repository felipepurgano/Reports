#!/usr/bin/env python
"""
Script para testar conexão com PostgreSQL
Execute: python test_postgres_connection.py
"""

import os
import sys

# Configurar Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')

import django
django.setup()

from sqlalchemy import create_engine, text, inspect
import getpass


def test_postgres_connection():
    """Testa a conexão com PostgreSQL de forma interativa."""
    
    print("\n" + "="*60)
    print("Teste de Conexão PostgreSQL")
    print("="*60)
    
    # Obter credenciais do usuário
    print("\nForneça as credenciais do PostgreSQL:")
    host = input("Host (padrão: localhost): ").strip() or "localhost"
    port = input("Porta (padrão: 5432): ").strip() or "5432"
    database = input("Nome do banco (padrão: teste): ").strip() or "teste"
    username = input("Usuário (padrão: postgres): ").strip() or "postgres"
    password = getpass.getpass("Senha: ")
    
    # Verificar entrada
    if not database:
        print("\n✗ Erro: Nome do banco é obrigatório")
        return False
    
    try:
        # Montar string de conexão
        from urllib.parse import quote_plus
        password_encoded = quote_plus(password or "")
        connection_string = (
            f"postgresql+psycopg2://{username}:{password_encoded}"
            f"@{host}:{port}/{database}"
        )
        
        print(f"\n⏳ Conectando a: {host}:{port}/{database}...")
        
        # Tentar conexão
        engine = create_engine(connection_string)
        
        with engine.connect() as conn:
            # Teste 1: Validar banco conectado
            result = conn.execute(text("SELECT current_database()"))
            db_name = result.scalar()
            
            if db_name != database:
                print(f"✗ Erro: Banco conectado ({db_name}) diferente do esperado ({database})")
                return False
            
            print(f"✓ Conectado com sucesso ao banco: {db_name}")
            
            # Teste 2: Obter versão do PostgreSQL
            result = conn.execute(text("SELECT version()"))
            version = result.scalar()
            print(f"✓ Versão: {version.split(',')[0]}")
            
            # Teste 3: Listar tabelas
            inspector = inspect(engine)
            tables = inspector.get_table_names()
            
            if tables:
                print(f"✓ Tabelas encontradas ({len(tables)}):")
                for table in tables:
                    col_count = len(inspector.get_columns(table))
                    print(f"    • {table} ({col_count} colunas)")
            else:
                print("ℹ Nenhuma tabela encontrada no schema public")
            
            # Teste 4: Informações do banco
            result = conn.execute(text(
                "SELECT datname, pg_size_pretty(pg_database.datsize('teste')) as size "
                "FROM pg_database WHERE datname = %s",
                [database]
            ))
            
            # Teste 5: Estatísticas
            result = conn.execute(text(
                """
                SELECT 
                    COUNT(*) as num_tables,
                    SUM(n_live_tup)::bigint as total_rows
                FROM pg_stat_user_tables
                """
            ))
            stats = result.fetchone()
            
            print(f"\n📊 Estatísticas do Banco:")
            print(f"    • Tabelas: {stats[0]}")
            print(f"    • Total de Linhas: {stats[1]:,}" if stats[1] else "    • Total de Linhas: 0")
            
            print("\n" + "="*60)
            print("✓ Todos os testes passaram com sucesso!")
            print("="*60 + "\n")
            
            # Salvar credenciais para próxima vez
            save = input("Deseja salvar as credenciais para próximo teste? (s/n): ").lower()
            if save == 's':
                config_content = f"""# PostgreSQL Connection Config
# Gerado automaticamente pelo script test_postgres_connection.py

HOST={host}
PORT={port}
DATABASE={database}
USERNAME={username}
PASSWORD={password}
"""
                with open('.postgres_config', 'w') as f:
                    f.write(config_content)
                print("✓ Credenciais salvas em .postgres_config")
            
            return True
        
    except Exception as e:
        print(f"\n✗ Erro na conexão: {str(e)}")
        
        # Sugestões baseado no erro
        error_str = str(e).lower()
        if 'password authentication failed' in error_str:
            print("\n💡 Sugestão: Verifique a senha fornecida")
        elif 'connection refused' in error_str:
            print("\n💡 Sugestão: Verifique se PostgreSQL está rodando")
            print("   No Windows: Services → PostgreSQL")
            print("   No Linux: sudo systemctl start postgresql")
        elif 'does not exist' in error_str:
            print("\n💡 Sugestão: Crie o banco 'teste':")
            print("   CREATE DATABASE teste;")
        elif 'could not translate' in error_str:
            print("\n💡 Sugestão: Verifique o host (localhost ou 127.0.0.1)")
        
        return False


if __name__ == '__main__':
    success = test_postgres_connection()
    sys.exit(0 if success else 1)
