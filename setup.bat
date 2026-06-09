@echo off
REM Script de instalação para Kingdom of Shadows
REM Este script instala automaticamente todas as dependências necessárias

echo.
echo ========================================
echo  Kingdom of Shadows - Setup Installer
echo ========================================
echo.

REM Verificar se Python está instalado
python --version >nul 2>&1
if errorlevel 1 (
    echo [ERRO] Python não está instalado ou não está no PATH!
    echo.
    echo Por favor, instale Python 3.7+ de https://www.python.org/
    echo Certifique-se de marcar a opção "Add Python to PATH" durante a instalação.
    pause
    exit /b 1
)

echo [OK] Python encontrado!
python --version
echo.

REM Instalar dependências
echo Instalando dependências...
pip install -r requirements.txt

if errorlevel 1 (
    echo.
    echo [ERRO] Falha ao instalar dependências!
    pause
    exit /b 1
)

echo.
echo ========================================
echo  Instalação Concluída Com Sucesso!
echo ========================================
echo.
echo Para executar o jogo, use:
echo   python main.py
echo.
echo Ou pressione qualquer tecla para iniciar o jogo agora...
pause

python main.py
