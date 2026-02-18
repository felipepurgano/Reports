from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import FileResponse, JsonResponse
from django.core.paginator import Paginator
from apps.utils.decorators import role_required
from apps.auth.audit_utils import log_audit_action
from apps.connections.models import Connection
from .models import Report
from .forms import ReportForm
from .sql_validator import validar_sql
from .utils import execute_report_query, export_to_excel, export_to_csv, export_to_pdf, export_to_xml
import pandas as pd
import json


@login_required(login_url='auth:login')
def reports_list(request):
    """Lista todos os relatórios ativos."""
    reports = Report.objects.filter(is_active=True).order_by('-created_at')
    
    return render(request, 'reports/index.html', {'reports': reports})


@login_required(login_url='auth:login')
def report_view(request, pk):
    """Visualiza um relatório com seus dados."""
    report = get_object_or_404(Report, pk=pk, is_active=True)
    
    # Registrar visualização do relatório no audit log
    log_audit_action(
        request,
        action='report_view',
        description=f'Relatório "{report.name}" foi visualizado',
        changes={'report_id': report.id, 'report_name': report.name}
    )
    
    # Paginação
    page = request.GET.get('page', 1)
    per_page = request.GET.get('per_page', 25)
    
    # Filtros
    filters = {
        'page': int(page),
        'per_page': int(per_page),
        'data_inicio': request.GET.get('data_inicio'),
        'data_fim': request.GET.get('data_fim'),
    }
    
    try:
        try:
            engine = report.connection.get_engine()
        except FileNotFoundError as e:
            messages.error(request, f'Erro: {str(e)}')
            return redirect('reports:list')
        
        result = execute_report_query(engine, report.sql_query, filters)
        
        context = {
            'report': report,
            'rows': result['rows'],
            'columns': result['columns'],
            'page': result['page'],
            'per_page': result['per_page'],
            'total_pages': result['total_pages'],
            'total_rows': result['total'],
            'data_inicio': filters['data_inicio'],
            'data_fim': filters['data_fim'],
        }
        
        return render(request, 'reports/view.html', context)
    
    except Exception as e:
        messages.error(request, f'Erro ao executar relatório: {str(e)}')
        return redirect('reports:list')


@login_required(login_url='auth:login')
@role_required('ADMIN', 'TI')
def report_create(request):
    """Cria um novo relatório."""
    if request.method == 'POST':
        form = ReportForm(request.POST)
        if form.is_valid():
            # Valida o SQL
            sql_query = form.cleaned_data['sql_query']
            connection = form.cleaned_data['connection']
            
            try:
                engine = connection.get_engine()
                valido, mensagem = validar_sql(sql_query, engine)
                
                if not valido:
                    messages.error(request, mensagem)
                    return render(request, 'reports/report_form.html', {'form': form})
            
            except Exception as e:
                messages.error(request, f'Erro ao validar SQL: {str(e)}')
                return render(request, 'reports/report_form.html', {'form': form})
            
            report = form.save()
            
            # Registrar criação do relatório no audit log
            log_audit_action(
                request,
                action='report_create',
                description=f'Relatório "{report.name}" foi criado com sucesso',
                changes={
                    'name': report.name,
                    'connection': str(connection),
                    'output_format': report.output_format
                }
            )
            
            messages.success(request, 'Relatório criado com sucesso!')
            return redirect('reports:list')
    else:
        form = ReportForm()
    
    return render(request, 'reports/report_form.html', {'form': form})


@login_required(login_url='auth:login')
@role_required('ADMIN', 'TI')
def report_edit(request, pk):
    """Edita um relatório existente."""
    report = get_object_or_404(Report, pk=pk)
    
    # Guardar valores antigos para auditoria
    old_values = {
        'name': report.name,
        'connection': str(report.connection),
        'output_format': report.output_format
    }
    
    if request.method == 'POST':
        form = ReportForm(request.POST, instance=report)
        if form.is_valid():
            # Valida o SQL
            sql_query = form.cleaned_data['sql_query']
            connection = form.cleaned_data['connection']
            
            try:
                engine = connection.get_engine()
                valido, mensagem = validar_sql(sql_query, engine)
                
                if not valido:
                    messages.error(request, mensagem)
                    return render(request, 'reports/report_form.html', {'form': form, 'report': report})
            
            except FileNotFoundError as e:
                messages.error(request, f'Erro de conexão: {str(e)}')
                return render(request, 'reports/report_form.html', {'form': form, 'report': report})
            except Exception as e:
                messages.error(request, f'Erro ao validar SQL: {str(e)}')
                return render(request, 'reports/report_form.html', {'form': form, 'report': report})
            
            report = form.save()
            
            # Calcular mudanças
            new_values = {
                'name': report.name,
                'connection': str(report.connection),
                'output_format': report.output_format
            }
            
            changes = {}
            for key in old_values:
                if old_values[key] != new_values[key]:
                    changes[key] = {'old_value': old_values[key], 'new_value': new_values[key]}
            
            # Registrar edição no audit log
            if changes:
                log_audit_action(
                    request,
                    action='report_edit',
                    description=f'Relatório "{report.name}" foi editado com {len(changes)} mudança(s)',
                    changes=changes
                )
            
            messages.success(request, 'Relatório atualizado com sucesso!')
            return redirect('reports:list')
    else:
        form = ReportForm(instance=report)
    
    return render(request, 'reports/report_form.html', {'form': form, 'report': report})


@login_required(login_url='auth:login')
def report_export_excel(request, pk):
    """Exporta um relatório para Excel."""
    report = get_object_or_404(Report, pk=pk, is_active=True)
    
    try:
        engine = report.connection.get_engine()
        # Limpar SQL: remover ponto-e-vírgula
        sql_query = report.sql_query.strip()
        if sql_query.endswith(';'):
            sql_query = sql_query[:-1].strip()
        
        df = pd.read_sql(sql_query, engine)
        
        if df.empty:
            messages.warning(request, 'O relatório não retornou dados')
            return redirect('reports:view', pk=pk)
        
        # Registrar download do relatório no audit log
        log_audit_action(
            request,
            action='report_download',
            description=f'Relatório "{report.name}" foi exportado para Excel',
            changes={'report_id': report.id, 'export_format': 'XLSX', 'rows': len(df)}
        )
        
        output = export_to_excel(df, report.name)
        filename = f"{report.name}.xlsx".replace(" ", "_")
        
        return FileResponse(
            output,
            as_attachment=True,
            filename=filename,
            content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet'
        )
    
    except Exception as e:
        messages.error(request, f'Erro ao gerar Excel: {str(e)}')
        return redirect('reports:view', pk=pk)


@login_required(login_url='auth:login')
def report_export_csv(request, pk):
    """Exporta um relatório para CSV."""
    report = get_object_or_404(Report, pk=pk, is_active=True)
    
    try:
        engine = report.connection.get_engine()
        # Limpar SQL: remover ponto-e-vírgula
        sql_query = report.sql_query.strip()
        if sql_query.endswith(';'):
            sql_query = sql_query[:-1].strip()
        
        df = pd.read_sql(sql_query, engine)
        
        if df.empty:
            messages.warning(request, 'O relatório não retornou dados')
            return redirect('reports:view', pk=pk)
        
        # Registrar download do relatório no audit log
        log_audit_action(
            request,
            action='report_download',
            description=f'Relatório "{report.name}" foi exportado para CSV',
            changes={'report_id': report.id, 'export_format': 'CSV', 'rows': len(df)}
        )
        
        output = export_to_csv(df)
        filename = f"{report.name}.csv".replace(" ", "_")
        
        return FileResponse(
            output,
            as_attachment=True,
            filename=filename,
            content_type='text/csv'
        )
    
    except Exception as e:
        messages.error(request, f'Erro ao gerar CSV: {str(e)}')
        return redirect('reports:view', pk=pk)


@login_required(login_url='auth:login')
def report_export(request, pk):
    """Exporta um relatório no formato configurado."""
    report = get_object_or_404(Report, pk=pk, is_active=True)
    
    try:
        engine = report.connection.get_engine()
        # Limpar SQL: remover ponto-e-vírgula
        sql_query = report.sql_query.strip()
        if sql_query.endswith(';'):
            sql_query = sql_query[:-1].strip()
        
        df = pd.read_sql(sql_query, engine)
        
        if df.empty:
            messages.warning(request, 'O relatório não retornou dados')
            return redirect('reports:view', pk=pk)
        
        # Determinar o formato de export baseado no output_format do relatório
        output_format = report.output_format.lower()
        
        if output_format == 'xlsx':
            output = export_to_excel(df, report.name)
            filename = f"{report.name}.xlsx".replace(" ", "_")
            content_type = 'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet'
        
        elif output_format == 'csv':
            output = export_to_csv(df)
            filename = f"{report.name}.csv".replace(" ", "_")
            content_type = 'text/csv'
        
        elif output_format == 'pdf':
            output = export_to_pdf(df, report.name)
            filename = f"{report.name}.pdf".replace(" ", "_")
            content_type = 'application/pdf'
        
        elif output_format == 'xml':
            output = export_to_xml(df, report.name)
            filename = f"{report.name}.xml".replace(" ", "_")
            content_type = 'application/xml'
        
        else:
            # Fallback para Excel se formato desconhecido
            output = export_to_excel(df, report.name)
            filename = f"{report.name}.xlsx".replace(" ", "_")
            content_type = 'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet'
        
        # Registrar download do relatório no audit log
        log_audit_action(
            request,
            action='report_download',
            description=f'Relatório "{report.name}" foi exportado para {output_format.upper()}',
            changes={'report_id': report.id, 'export_format': output_format.upper(), 'rows': len(df)}
        )
        
        return FileResponse(
            output,
            as_attachment=True,
            filename=filename,
            content_type=content_type
        )
    
    except Exception as e:
        messages.error(request, f'Erro ao gerar relatório: {str(e)}')
        return redirect('reports:view', pk=pk)


@login_required(login_url='auth:login')
@role_required('ADMIN', 'TI')
def report_delete(request, pk):
    """Deleta um relatório."""
    report = get_object_or_404(Report, pk=pk)
    
    if request.method == 'POST':
        # Registrar deleção no audit log ANTES de deletar
        log_audit_action(
            request,
            action='report_delete',
            description=f'Relatório "{report.name}" foi deletado',
            changes={
                'name': report.name,
                'connection': str(report.connection),
                'output_format': report.output_format
            }
        )
        
        report.delete()
        messages.success(request, 'Relatório deletado com sucesso!')
        return redirect('reports:list')
    
    return render(request, 'reports/report_confirm_delete.html', {'report': report})


@login_required(login_url='auth:login')
@role_required('ADMIN', 'TI')
def test_sql(request):
    """Testa a sintaxe de uma query SQL e retorna preview dos dados."""
    if request.method == 'POST':
        try:
            # Suportar JSON e POST tradicional
            if request.content_type == 'application/json':
                data = json.loads(request.body)
                connection_id = data.get('connection_id')
                sql_query = data.get('sql_query')
            else:
                connection_id = request.POST.get('connection_id')
                sql_query = request.POST.get('sql_query')
            
            if not connection_id or not sql_query:
                return JsonResponse({
                    'success': False,
                    'error': 'Connection ID e SQL query são obrigatórios.'
                }, status=400)
            
            connection = get_object_or_404(Connection, pk=connection_id)
            
            try:
                engine = connection.get_engine()
            except FileNotFoundError as e:
                return JsonResponse({
                    'success': False,
                    'error': str(e)
                }, status=400)
            
            # Limpar SQL: remover ponto-e-vírgula
            sql_query = sql_query.strip()
            if sql_query.endswith(';'):
                sql_query = sql_query[:-1].strip()
            
            # Validar SQL
            valido, mensagem = validar_sql(sql_query, engine)
            
            if not valido:
                return JsonResponse({
                    'success': False,
                    'error': mensagem
                }, status=400)
            
            # Executar query e obter dados
            try:
                df = pd.read_sql(sql_query, engine)
                
                if df.empty:
                    return JsonResponse({
                        'success': True,
                        'columns': [],
                        'rows': [],
                        'row_count': 0,
                        'message': 'Query executada, mas nenhum resultado foi encontrado.'
                    })
                
                # Converter para formato JSON (primeiras 20 linhas)
                rows_preview = df.head(20).to_dict('records')
                columns = df.columns.tolist()
                row_count = len(df)
                
                return JsonResponse({
                    'success': True,
                    'columns': columns,
                    'rows': rows_preview,
                    'row_count': row_count,
                    'message': f'Success! Query retornou {row_count} linha(s).'
                })
            
            except Exception as e:
                return JsonResponse({
                    'success': False,
                    'error': f'Erro ao executar SQL: {str(e)}'
                }, status=400)
        
        except Connection.DoesNotExist:
            return JsonResponse({
                'success': False,
                'error': 'Conexão não encontrada.'
            }, status=404)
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
    
    return JsonResponse({'success': False, 'error': 'Método não permitido'}, status=405)
