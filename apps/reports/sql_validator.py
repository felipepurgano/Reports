import re
from sqlalchemy import text, inspect


SQL_PROIBIDOS = [
    r"\bDELETE\b",
    r"\bUPDATE\b",
    r"\bINSERT\b",
    r"\bDROP\b",
    r"\bTRUNCATE\b",
    r"\bALTER\b",
    r"\bCREATE\b",
    r"\bREPLACE\b",
    r"\bMERGE\b",
    r"\bEXEC\b",
    r"\bCALL\b"
]


def validar_sql(sql: str, engine=None):
    """
    Valida se o SQL é seguro para execução como relatório.
    Retorna (True, mensagem) ou (False, erro)
    """
    if not sql:
        return False, "SQL vazio."
    
    sql_original = sql
    sql_upper = sql.strip().upper()
    
    # 1️⃣ Bloqueia múltiplas queries
    if ";" in sql_original.strip().rstrip(";"):
        return False, "Múltiplos comandos SQL não são permitidos."
    
    # 2️⃣ Bloqueia comandos perigosos
    for padrao in SQL_PROIBIDOS:
        if re.search(padrao, sql_upper):
            comando = padrao.replace(r"\b", "")
            return False, f"Comando proibido detectado: {comando}"
    
    # 3️⃣ Garante que é SELECT (ou WITH + SELECT)
    if not (sql_upper.startswith("SELECT") or sql_upper.startswith("WITH")):
        return False, "Apenas comandos SELECT são permitidos."
    
    # 4️⃣ Validação opcional via banco
    if engine:
        try:
            db_type = engine.url.drivername.lower()
            
            with engine.connect() as conn:
                # Para SQLite, executar com LIMIT 1 em vez de EXPLAIN
                if 'sqlite' in db_type:
                    # Tenta executar a query com LIMIT 1 para validar sintaxe e tabelas
                    test_sql = f"{sql_original} LIMIT 1"
                    result = conn.execute(text(test_sql))
                    result.close()
                else:
                    # Para outros bancos, usar EXPLAIN
                    conn.execute(text(f"EXPLAIN {sql_original}"))
        except Exception as e:
            error_msg = str(e).lower()
            
            # Se o erro for por tabela/coluna não encontrada, avisar
            if any(keyword in error_msg for keyword in ['no such table', 'table', 'column', 'not found', 'does not exist', 'unknown column']):
                return False, (
                    f"Tabela ou coluna não encontrada no banco de dados. "
                    f"Verifique se os nomes das tabelas e colunas estão corretos. "
                    f"Detalhes: {str(e)}"
                )
            
            # Se for erro de sintaxe real
            return False, f"Erro de sintaxe SQL: {str(e)}"
    
    return True, "SQL válido."
