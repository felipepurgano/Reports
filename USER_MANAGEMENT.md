# Sistema de Gerenciamento de Usuários e Permissões

## Visão Geral

O sistema agora possui um gerenciamento completo de usuários e permissões baseado em papéis (roles). Apenas usuários com cargo **ADMIN** ou **TI** podem acessar esta seção.

## Estrutura Implementada

### Models

#### `Permission`
Define as permissões granulares do sistema. Cada permissão tem:
- **code**: Código único (ex: `create_queries`)
- **name**: Nome descritivo
- **description**: Descrição detalhada

**Permissões Disponíveis:**
1. **Criar e editar SELECTs** - Permite criar, editar e validar consultas SQL
2. **Visualizar e baixar relatórios** - Permite acessar e exportar relatórios
3. **Alterar extensões de relatórios** - Permite mudar formatos de exportação
4. **Gerenciar conexões com banco de dados** - Permite adicionar e testar conexões
5. **Gerenciar usuários e permissões** - Permite criar, editar usuários
6. **Deletar relatórios** - Permite remover relatórios

#### `UserProfile` (Atualizado)
Agora possui um campo `permissions` com relação Many-to-Many com o modelo `Permission`.

**Método:**
- `has_permission(permission_code)`: Verifica se usuário tem uma permissão específica

### Roles (Cargos)

- **ADMIN**: Acesso total ao sistema com todas as permissões
- **TI**: Gerencia usuários, conexões e relatórios
- **USUARIO**: Acesso limitado aos relatórios (sem permissões administrativas)

## Funcionalidades

### 1. Listar Usuários
**URL:** `/auth/users/`

Página que mostra:
- Lista completa de usuários cadastrados
- Nome de usuário, e-mail e nome real
- Cargo/Role atribuído
- Permissões concedidas (em badges)
- Data de cadastro
- Botões de ação (editar, deletar)

### 2. Criar Novo Usuário
**URL:** `/auth/users/create/`

Formulário para criar usuários com:
- **Nome de usuário** (obrigatório, único)
- **Primeiro nome e sobrenome** (opcional)
- **E-mail** (opcional)
- **Senha** (obrigatória)
- **Cargo/Role** (obrigatório)
- **Permissões** com checkboxes (grid responsivo)

### 3. Editar Usuário
**URL:** `/auth/users/<user_id>/edit/`

Permite editar:
- Primeiro nome e sobrenome
- E-mail
- Status ativo/inativo
- Cargo/Role
- Permissões individuais

### 4. Deletar Usuário
**URL:** `/auth/users/<user_id>/delete/`

Página de confirmação antes de deletar um usuário (ação irreversível).

## Como Usar

### Acessar o Gerenciamento de Usuários

1. Faça login como admin ou usuário TI
2. Na navbar superior, clique em **"Usuários"**
3. Você será redirecionado para a lista de usuários

### Criar um Novo Usuário

1. Na página de usuários, clique em **"Novo Usuário"**
2. Preencha os dados:
   - Nome de usuário (único no sistema)
   - Dados pessoais (opcional)
   - Defina o cargo (ADMIN, TI ou USUARIO)
   - Selecione as permissões desejadas (clique nos checkboxes)
3. Clique em **"Criar Usuário"**

### Editar Permissões de um Usuário

1. Na lista de usuários, clique no ícone de **lápis** (editar)
2. Modifique:
   - Dados pessoais
   - Cargo
   - Permissões (selecione/desselecione as checkboxes)
3. Clique em **"Salvar Alterações"**

### Desativar um Usuário

Ao editar um usuário, desmarque a opção **"Usuário Ativo"** para desativá-lo sem deletar seu registro.

## Segurança

- ✓ Apenas ADMIN e TI podem acessar gerenciamento de usuários
- ✓ Decorador `admin_or_ti_required` protege todas as views
- ✓ Nomes de usuários são únicos
- ✓ Permissões granulares garantem controle fino de acesso
- ✓ Confirmação antes de deletar usuários

## Validações

- Usuário não pode ser criado com nome já existente
- Cargo é obrigatório
- E-mail deve ser válido (se preenchido)

## Verificar Permissão no Código

Para verificar se um usuário tem uma permissão específica:

```python
if request.user.profile.has_permission('create_queries'):
    # Usuário pode criar queries
    pass
```

## Database

A estrutura de dados é mantida em:

```
apps/auth/models.py
├── Role (Cargos)
├── Permission (Permissões)
└── UserProfile (Perfil com referência a Permissões)
```

## Templates

Os templates estão em `templates/auth/`:
- `users_list.html` - Lista de usuários
- `user_form.html` - Formulário de criar/editar
- `user_confirm_delete.html` - Confirmação de deleção

## Próximos Passos Opcionais

1. Implementar verificação de permissões nas views de relatórios
2. Adicionar auditoria de quem criou/editou usuários
3. Implementar reset de senha por administrador
4. Adicionar histórico de login dos usuários
5. Implementar permissões por conexão de banco de dados

---

**Desenvolvido para:** Sistema de Relatórios Django
**Data:** Fevereiro 2026
