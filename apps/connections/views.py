from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import JsonResponse
from django.views.decorators.http import require_http_methods
from django.views.decorators.csrf import csrf_exempt
from urllib.parse import quote_plus
from sqlalchemy import create_engine, text
import json
import os

from apps.utils.decorators import role_required
from apps.auth.audit_utils import log_audit_action
from .models import Connection
from .forms import ConnectionForm


@login_required(login_url='auth:login')
@role_required('ADMIN', 'TI')
def connections_list(request):
    """Lista todas as conexões."""
    connections = Connection.objects.all().order_by('name')
    return render(request, 'admin/connections.html', {'connections': connections})


@login_required(login_url='auth:login')
@role_required('ADMIN', 'TI')
def connection_create(request):
    """Cria uma nova conexão."""
    if request.method == 'POST':
        form = ConnectionForm(request.POST)
        if form.is_valid():
            connection = form.save()
            
            # Registrar criação da conexão no audit log
            log_audit_action(
                request,
                action='connection_create',
                description=f'Conexão "{connection.name}" ({connection.get_db_type_display()}) foi criada com sucesso',
                changes={
                    'name': connection.name,
                    'db_type': connection.get_db_type_display(),
                    'host': connection.host or 'N/A',
                    'port': connection.port or 'N/A',
                    'database': connection.database
                }
            )
            
            messages.success(request, 'Conexão criada com sucesso!')
            return redirect('connections:connections_list')
    else:
        form = ConnectionForm()
    
    return render(request, 'admin/connection_form.html', {'form': form})


@login_required(login_url='auth:login')
@role_required('ADMIN', 'TI')
def connection_edit(request, pk):
    """Edita uma conexão existente."""
    connection = get_object_or_404(Connection, pk=pk)
    
    # Guardar valores antigos para auditoria
    old_values = {
        'name': connection.name,
        'db_type': connection.get_db_type_display(),
        'host': connection.host or 'N/A',
        'port': connection.port or 'N/A',
        'database': connection.database
    }
    
    if request.method == 'POST':
        form = ConnectionForm(request.POST, instance=connection)
        if form.is_valid():
            connection = form.save()
            
            # Calcular mudanças
            new_values = {
                'name': connection.name,
                'db_type': connection.get_db_type_display(),
                'host': connection.host or 'N/A',
                'port': connection.port or 'N/A',
                'database': connection.database
            }
            
            changes = {}
            for key in old_values:
                if old_values[key] != new_values[key]:
                    changes[key] = {'old_value': old_values[key], 'new_value': new_values[key]}
            
            # Registrar edição no audit log
            if changes:
                log_audit_action(
                    request,
                    action='connection_edit',
                    description=f'Conexão "{connection.name}" foi editada com {len(changes)} mudança(s)',
                    changes=changes
                )
            
            messages.success(request, 'Conexão atualizada com sucesso!')
            return redirect('connections:connections_list')
    else:
        form = ConnectionForm(instance=connection)
    
    return render(request, 'admin/connection_form.html', {'form': form, 'connection': connection})


@login_required(login_url='auth:login')
@role_required('ADMIN', 'TI')
def connection_delete(request, pk):
    """Deleta uma conexão."""
    connection = get_object_or_404(Connection, pk=pk)
    
    if request.method == 'POST':
        # Registrar deleção no audit log ANTES de deletar
        log_audit_action(
            request,
            action='connection_delete',
            description=f'Conexão "{connection.name}" ({connection.get_db_type_display()}) foi deletada',
            changes={
                'name': connection.name,
                'db_type': connection.get_db_type_display(),
                'host': connection.host or 'N/A',
                'port': connection.port or 'N/A',
                'database': connection.database
            }
        )
        
        connection.delete()
        messages.success(request, 'Conexão deletada com sucesso!')
        return redirect('connections:connections_list')
    
    return render(request, 'admin/connection_confirm_delete.html', {'connection': connection})


@login_required(login_url='auth:login')
@role_required('ADMIN', 'TI')
@require_http_methods(["POST"])
def test_connection(request):
    """Testa a conexão com o banco de dados."""
    try:
        data = json.loads(request.body)
        
        db_type = data.get('db_type')
        host = data.get('host', '')
        port = data.get('port', '')
        database = data.get('database')
        username = data.get('username', '')
        password = data.get('password', '')
        
        # Validação básica
        if not db_type or not database:
            return JsonResponse({
                'success': False,
                'error': 'Tipo de banco e nome do banco são obrigatórios.'
            }, status=400)
        
        # Criar engine dinamicamente baseado no tipo
        try:
            if db_type == 'mysql':
                if not host or not port or not username:
                    return JsonResponse({
                        'success': False,
                        'error': 'Para MySQL, host, porta e usuário são obrigatórios.'
                    }, status=400)
                
                password_encoded = quote_plus(password or "")
                connection_string = (
                    f"mysql+pymysql://{username}:{password_encoded}"
                    f"@{host}:{port}/{database}"
                )
            
            elif db_type == 'sqlite':
                # Verificar se o arquivo SQLite existe
                if not os.path.exists(database):
                    return JsonResponse({
                        'success': False,
                        'error': f'Arquivo SQLite não encontrado: {database}'
                    }, status=400)
                
                # Normalizar caminho para SQLite (converter backslashes para forward slashes)
                normalized_path = database.replace('\\', '/')
                connection_string = f"sqlite:///{normalized_path}"
            
            elif db_type == 'postgres':
                if not host or not port or not username:
                    return JsonResponse({
                        'success': False,
                        'error': 'Para PostgreSQL, host, porta e usuário são obrigatórios.'
                    }, status=400)
                
                password_encoded = quote_plus(password or "")
                connection_string = (
                    f"postgresql+psycopg2://{username}:{password_encoded}"
                    f"@{host}:{port}/{database}"
                )
            
            elif db_type == 'sqlserver':
                if not host or not port or not username:
                    return JsonResponse({
                        'success': False,
                        'error': 'Para SQL Server, host, porta e usuário são obrigatórios.'
                    }, status=400)
                
                password_encoded = quote_plus(password or "")
                connection_string = (
                    f"mssql+pyodbc://{username}:{password_encoded}"
                    f"@{host}:{port}/{database}"
                    "?driver=ODBC+Driver+17+for+SQL+Server"
                )
            
            else:
                return JsonResponse({
                    'success': False,
                    'error': 'Tipo de banco de dados não suportado.'
                }, status=400)
            
            # Tentar conectar
            engine = create_engine(connection_string)
            
            with engine.connect() as conn:
                # Executar query simples de teste que valida realmente a conexão
                if db_type == 'sqlite':
                    # PRAGMA database_list retorna informações sobre bancos conectados
                    result = conn.execute(text("PRAGMA database_list"))
                    databases = result.fetchall()
                    if not databases:
                        raise Exception('Não foi possível validar o banco SQLite')
                elif db_type == 'mysql':
                    # Testar com informações do banco
                    result = conn.execute(text("SELECT DATABASE()"))
                    db_name = result.scalar()
                    if db_name != database:
                        raise Exception(f'Banco de dados conectado diferente: {db_name}')
                elif db_type == 'postgres':
                    # Testar com consulta ao catálogo
                    result = conn.execute(text("SELECT current_database()"))
                    db_name = result.scalar()
                    if db_name != database:
                        raise Exception(f'Banco de dados conectado diferente: {db_name}')
                elif db_type == 'sqlserver':
                    # Testar com query padrão
                    result = conn.execute(text("SELECT DB_NAME()"))
                    db_name = result.scalar()
                    if db_name != database:
                        raise Exception(f'Banco de dados conectado diferente: {db_name}')
            
            return JsonResponse({
                'success': True,
                'message': f'Conexão com {db_type} testada com sucesso! ✓'
            })
        
        except Exception as e:
            error_message = str(e)
            # Tentar extrair mensagem de erro mais legível
            if 'Access denied' in error_message:
                error_message = 'Acesso negado. Verifique usuário e senha.'
            elif 'Unknown database' in error_message:
                error_message = 'Banco de dados não encontrado.'
            elif 'connection refused' in error_message.lower():
                error_message = 'Não foi possível conectar ao servidor. Verifique host e porta.'
            elif 'FATAL' in error_message:
                error_message = 'Erro de autenticação. Verifique credenciais.'
            elif 'Arquivo SQLite não encontrado' in error_message:
                error_message = error_message
            elif 'Banco de dados conectado diferente' in error_message:
                error_message = error_message
            elif 'Não foi possível validar' in error_message:
                error_message = error_message
            
            return JsonResponse({
                'success': False,
                'error': error_message
            }, status=400)
    
    except json.JSONDecodeError:
        return JsonResponse({
            'success': False,
            'error': 'Dados inválidos.'
        }, status=400)
    except Exception as e:
        return JsonResponse({
            'success': False,
            'error': f'Erro inesperado: {str(e)}'
        }, status=500)
