@echo off
REM Script de boot para o projeto Django (Windows)

echo 🚀 Iniciando Sistema de Relatórios Django...

REM Verificar se virtual env existe
if not exist "venv" (
    echo 📦 Criando ambiente virtual...
    python -m venv venv
)

REM Ativar ambiente virtual
call venv\Scripts\activate.bat

REM Instalar dependências
echo 📚 Instalando dependências...
pip install -q -r requirements.txt

REM Fazer migrações
echo 📦 Executando migrações...
python manage.py migrate --noinput

REM Criar dados iniciais
echo 👤 Criando dados iniciais...
python manage.py init_app

REM Iniciar servidor
echo.
echo ✅ Tudo pronto. Iniciando servidor...
echo 🌐 Acesse: http://localhost:8000/
echo 📊 Admin: http://localhost:8000/admin/
echo.

python manage.py runserver 0.0.0.0:8000
