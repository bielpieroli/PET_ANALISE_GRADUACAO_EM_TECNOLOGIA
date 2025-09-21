#!/bin/bash


# Configuração do ambiente
echo -e "\n========================================"
echo "💻 Configurando o ambiente virtual"
echo "========================================"
echo "Criando ambiente virtual..."
if ! python3 -m venv .venv; then
    echo "❌ Erro ao criar .venv."
    exit 1
fi

echo "Ativando .venv..."
if ! . .venv/bin/activate; then
    echo "❌ Erro ao ativar .venv."
    exit 1
fi

echo "Instalando dependências... (isso pode levar alguns segundos)"
if ! pip install -r requirements.txt > /dev/null 2>&1; then
    echo "❌ Falha ao instalar dependências."
    exit 1
fi

# Pergunta ao usuário
echo -e "\n========================================"
echo "🚀 Iniciando o programa"
echo "========================================"
while true; do
    read -p "Quantas unidades devem ser processadas? (Deixe em branco para todas): " nroUnidades
    
    if [ -z "$nroUnidades" ]; then
        echo "🔹 Processando TODAS as unidades..."
        break
    elif [[ "$nroUnidades" =~ ^[0-9]+$ ]] && [ "$nroUnidades" -gt 0 ]; then
        echo "🔹 Processando $nroUnidades unidades..."
        break
    else
        echo "❌ Entrada inválida. Digite um número inteiro positivo ou deixe em branco."
    fi
done

# Execução do scraper
echo -e "🏃 Vamos começar a rodar o scraper...\n"
if [ -z "$nroUnidades" ]; then
    if ! python3 SCRAPING/main.py; then
        echo -e "❌ Erro ao executar o scraper.\n"
        exit 1
    fi
else
    if ! python3 SCRAPING/main.py "$nroUnidades"; then
        echo -e "❌ Erro ao executar o scraper.\n"
        exit 1
    fi
fi

echo -e "\n✅ Finalizado o programa!"