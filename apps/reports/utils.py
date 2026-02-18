from io import BytesIO
import pandas as pd
from sqlalchemy import text
from reportlab.lib import colors
from reportlab.lib.pagesizes import letter, A4
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
import xml.etree.ElementTree as ET
import xml.dom.minidom as minidom


def export_to_excel(df, report_name):
    """Exporta DataFrame para Excel em memória."""
    output = BytesIO()
    with pd.ExcelWriter(output, engine='openpyxl') as writer:
        df.to_excel(writer, index=False, sheet_name='Relatório')
    
    output.seek(0)
    return output


def export_to_csv(df):
    """Exporta DataFrame para CSV em memória."""
    output = BytesIO()
    df.to_csv(output, index=False, encoding='utf-8')
    output.seek(0)
    return output


def execute_report_query(engine, sql_query, filters=None):
    """
    Executa a query de um relatório com paginação e filtros.
    """
    # Limpar SQL: remover ponto-e-vírgula e espaços extras
    sql_query = sql_query.strip()
    if sql_query.endswith(';'):
        sql_query = sql_query[:-1].strip()
    
    params = {}
    where_clauses = []
    
    # Aplica filtros se fornecidos
    if filters:
        if filters.get('data_inicio'):
            where_clauses.append("data_cadastro >= :data_inicio")
            params['data_inicio'] = filters['data_inicio']
        
        if filters.get('data_fim'):
            where_clauses.append("data_cadastro <= :data_fim")
            params['data_fim'] = filters['data_fim']
    
    where_sql = ""
    if where_clauses:
        where_sql = " WHERE " + " AND ".join(where_clauses)
    
    # SQL paginado
    page = filters.get('page', 1) if filters else 1
    per_page = filters.get('per_page', 25) if filters else 25
    
    params['limit'] = per_page
    params['offset'] = (page - 1) * per_page
    
    paginated_sql = f"""
    SELECT * FROM (
        {sql_query}
    ) AS base
    {where_sql}
    LIMIT :limit OFFSET :offset
    """
    
    # SQL para contagem total
    count_sql = f"""
    SELECT COUNT(*) as total FROM (
        {sql_query}
    ) AS base
    {where_sql}
    """
    
    with engine.connect() as conn:
        result = conn.execute(text(paginated_sql), params)
        rows = result.fetchall()
        columns = list(result.keys())
        
        # Converter Row objects em dicionários para o template
        rows_dict = [dict(row._mapping) for row in rows]
        
        total = conn.execute(text(count_sql), params).scalar()
    
    total_pages = (total + per_page - 1) // per_page if total else 1
    
    return {
        'rows': rows_dict,
        'columns': columns,
        'total': total,
        'page': page,
        'per_page': per_page,
        'total_pages': total_pages,
    }


def export_to_pdf(df, report_name):
    """Exporta DataFrame para PDF em memória."""
    output = BytesIO()
    
    # Preparar dados para a tabela
    data = [list(df.columns)] + df.values.tolist()
    
    # Limitar dados se muito grande
    max_rows = 100
    if len(data) > max_rows:
        data = data[:max_rows] + [['...', '...'] * len(df.columns)]
    
    # Criar PDF
    doc = SimpleDocTemplate(output, pagesize=A4)
    story = []
    
    # Título
    styles = getSampleStyleSheet()
    title_style = ParagraphStyle(
        'CustomTitle',
        parent=styles['Heading1'],
        fontSize=16,
        textColor=colors.HexColor('#1f77b4'),
        spaceAfter=30,
    )
    title = Paragraph(report_name, title_style)
    story.append(title)
    story.append(Spacer(1, 0.3*inch))
    
    # Tabela
    table = Table(data)
    table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#1f77b4')),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
        ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, 0), 10),
        ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
        ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
        ('GRID', (0, 0), (-1, -1), 1, colors.black),
        ('FONTSIZE', (0, 1), (-1, -1), 8),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor('#f0f0f0')]),
    ]))
    
    story.append(table)
    doc.build(story)
    output.seek(0)
    return output


def export_to_xml(df, report_name):
    """Exporta DataFrame para XML em memória."""
    root = ET.Element('relatorio')
    root.set('nome', report_name)
    
    registros = ET.SubElement(root, 'registros')
    registros.set('total', str(len(df)))
    
    for idx, row in df.iterrows():
        registro = ET.SubElement(registros, 'registro')
        registro.set('id', str(idx + 1))
        
        for col in df.columns:
            campo = ET.SubElement(registro, col.lower().replace(' ', '_'))
            campo.text = str(row[col]) if pd.notna(row[col]) else ''
    
    # Formatar XML com indentação
    xml_str = minidom.parseString(ET.tostring(root)).toprettyxml(indent='  ')
    
    # Remover primeira linha e extra whitespace
    xml_lines = xml_str.split('\n')[1:]
    xml_str = '\n'.join(line for line in xml_lines if line.strip())
    
    output = BytesIO()
    output.write(xml_str.encode('utf-8'))
    output.seek(0)
    return output
