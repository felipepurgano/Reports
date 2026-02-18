# Configuração do PostgreSQL no Sistema de Relatórios

## 📋 Informações Necessárias

Para conectar ao seu banco PostgreSQL "teste", você precisará fornecer:

- **Host**: localhost (ou 127.0.0.1)
- **Porta**: 5432 (padrão do PostgreSQL)
- **Nome do Banco (Database)**: teste
- **Usuário**: [Seu usuário PostgreSQL] (geralmente `postgres` ou outro que criou)
- **Senha**: [Sua senha PostgreSQL]

## 🔧 Passos para Adicionar a Conexão

### 1. Acessar a Página de Conexões
- Faça login no sistema
- Clique em **Conexões** no menu superior (visível apenas para ADMIN/TI)

### 2. Criar Nova Conexão
- Clique no botão **"+ Nova Conexão"** (ou equivalente)
- Ou vá para: `http://localhost:8000/admin-panel/connections/`

### 3. Preencher os Campos

**Nome da Conexão:**
```
Teste PostgreSQL
```
(ou outro nome descritivo)

**Tipo de Banco de Dados:**
```
PostgreSQL
```

**Host:**
```
localhost
```

**Porta:**
```
5432
```

**Nome do Banco (Database):**
```
teste
```

**Usuário:**
```
postgres
``` 
(ou o usuário que você criou)

**Senha:**
```
[sua_senha_aqui]
```
(a senha que você definiu durante a instalação do PostgreSQL)

### 4. Testar a Conexão

- Clique no botão **🔌 Testar Conexão**
- O sistema tentará estabelecer uma conexão com o banco
- Se bem-sucedido, você verá: ✓ Conexão testada com sucesso!
- Se falhar, verifique as credenciais e tente novamente

### 5. Salvar a Conexão

- Após passar no teste, clique em **Salvar Conexão**
- A conexão será armazenada e pronta para usar

## 🧪 Testando Queries

Após adicionar a conexão, você pode:

1. Criar um novo relatório
2. Selecionar a conexão PostgreSQL que criou
3. Escrever uma query SQL, por exemplo:
   ```sql
   SELECT version();
   ```
4. O sistema executará a query no banco PostgreSQL

## ⚙️ Detalhes Técnicos

O sistema usa:
- **Biblioteca**: SQLAlchemy + psycopg2
- **String de Conexão**: `postgresql+psycopg2://usuario:senha@host:porta/database`
- **Recursos Suportados**:
  - ✓ SELECT queries
  - ✓ CTEs (Common Table Expressions)
  - ✓ Window Functions
  - ✓ Views
  - ✓ Stored Procedures (read-only)

## 🚨 Possíveis Erros

### "FATAL: password authentication failed"
- A senha está incorreta
- Verifique a senha fornecida no setup do PostgreSQL

### "connection refused"
- PostgreSQL não está rodando
- Verifique se o serviço PostgreSQL está iniciado

### "database 'teste' does not exist"
- O banco de dados não foi criado
- Crie o banco usando:
  ```sql
  CREATE DATABASE teste;
  ```

### "could not translate host name"
- Host inválido
- Use `localhost` ou `127.0.0.1`

## 📖 Próximos Passos

Após conectar com sucesso:
1. Crie um novo relatório (menu: Relatórios → + Novo)
2. Selecione a conexão PostgreSQL
3. Escreva suas queries SQL
4. Execute e visualize os resultados
5. Exporte em várias formatos (Excel, PDF, CSV)

## ✅ Validação da Conexão

Se após o teste você vir:
```
✓ Sucesso! Conexão com postgres testada com sucesso!
Banco de dados conectado: teste
```

Significa que:
- ✓ Host está acessível
- ✓ Credenciais estão corretas
- ✓ Banco de dados existe
- ✓ Sistema pode executar queries
