#!/bin/bash
# Script de instalação para Kingdom of Shadows (Mac/Linux)

echo ""
echo "========================================"
echo "  Kingdom of Shadows - Setup Installer"
echo "========================================"
echo ""

# Verificar se Python está instalado
if ! command -v python3 &> /dev/null; then
    echo "[ERRO] Python 3 não está instalado!"
    echo ""
    echo "Por favor, instale Python 3.7+ usando:"
    echo "  Ubuntu/Debian: sudo apt-get install python3 python3-pip"
    echo "  macOS: brew install python3"
    echo ""
    exit 1
fi

echo "[OK] Python encontrado!"
python3 --version
echo ""

# Instalar dependências
echo "Instalando dependências..."
pip3 install -r requirements.txt

if [ $? -ne 0 ]; then
    echo ""
    echo "[ERRO] Falha ao instalar dependências!"
    exit 1
fi

echo ""
echo "========================================"
echo "  Instalação Concluída Com Sucesso!"
echo "========================================"
echo ""
echo "Para executar o jogo, use:"
echo "  python3 main.py"
echo ""
read -p "Pressione Enter para iniciar o jogo agora..."

python3 main.py
