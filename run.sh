#!/bin/bash
# Script de boot para o projeto Django

echo "🚀 Iniciando Sistema de Relatórios Django..."

# Verificar se virtual env existe
if [ ! -d "venv" ]; then
    echo "📦 Criando ambiente virtual..."
    python -m venv venv
fi

# Ativar ambiente virtual
if [ -f "venv/Scripts/activate" ]; then
    source venv/Scripts/activate
elif [ -f "venv/bin/activate" ]; then
    source venv/bin/activate
fi

# Instalar dependências
echo "📚 Instalando dependências..."
pip install -q -r requirements.txt

# Fazer migrações
echo "📦 Executando migrações..."
python manage.py migrate --noinput

# Criar dados iniciais
echo "👤 Criando dados iniciais..."
python manage.py init_app

# Iniciar servidor
echo ""
echo "✅ Tudo pronto! Iniciando servidor..."
echo "🌐 Acesse: http://localhost:8000/"
echo "📊 Admin: http://localhost:8000/admin/"
echo ""

python manage.py runserver 0.0.0.0:8000
